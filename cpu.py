"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    This file is the CPU part of my simulator. It has the registers, the
    memory, and the program counter, and a function that runs one instruction
    at a time. It can run add, sub, addi, lw, sw, beq, bne, jal, jalr, and ecall.

Assignment Information:
    Assignment:     CPU Framework
    Team ID:        ### - ## (e.g. LC1 - 01; for section LC1, team 01)
    Author:         Edison Zheng, zhen1058@purdue.edu
    Date:           11/26/2026

Contributors:
    Name, login@purdue [repeat for each]

    My contributor(s) helped me:
    [ ] understand the assignment expectations without
        telling me how they will approach it.
    [ ] understand different ways to think about a solution
        without helping me plan my solution.
    [ ] think through the meaning of a specific error or
        bug present in my code without looking at my code.
    Note that if you helped somebody else with their code, you
    have to list that person as a contributor here as well.

Academic Integrity Statement:
    I have not used source code obtained from any unauthorized
    source, either modified or unmodified; nor have I provided
    another student access to my code.  The project I am
    submitting is my own original work.
"""
import constants, decoder


def to_signed(value):
    """Interpret a 32-bit unsigned number as a signed (two's complement) number."""
    value &= constants.MASK32
    # If bit 31 is 1 the number is negative
    return value - (1 << 32) if value & 0x80000000 else value

# Register File Class
# The 32 registers where instructions get and store their values
class RegisterFile:

    def __init__(self):
        # 32 registers that all start at 0
        self.regs = [0]*32

    def read(self, index):
        # Get the value in a register
        return self.regs[index]

    def write(self, index, value):
        if index == 0:  # x0 always stays 0
            return
        # Keep the value to 32 bits
        self.regs[index] = value & constants.MASK32
        return

# Memory Class
# Stores the program and data as a list of bytes
class Memory:
    def __init__(self, size=4096):
        # 4096 bytes that all start at 0
        self.data = [0]*size

    def read_word(self, address):
        d = self.data
        # Lowest byte is at the lowest address (little-endian)
        return d[address] | d[address+1] << 8 | d[address+2] << 16 | d[address+3] << 24

    def write_word(self, address, value):
        value &= constants.MASK32
        for i in range(4):
            # Store one byte at a time, lowest byte first
            self.data[address + i] = (value >> (8*i)) & 0xFF

    def load_program(self, words):
        # Put each instruction in memory starting at address 0
        for i, word in enumerate(words):
            self.write_word(0+4*i, word)

# CPU Class
# Puts the registers, memory, and program counter together
class CPU:
    def __init__(self, mem_size=4096):
        self.regs = RegisterFile()
        self.mem = Memory(mem_size)
        self.pc = 0  # address of the next instruction

    def fetch(self):
        # Read the instruction at the program counter
        return self.mem.read_word(self.pc)

# Running the CPU

# Error handling
class IllegalInstruction(Exception):
    # Used when an instruction is not supported
    pass


class CycleLimitExceeded(Exception):
    # Used when a program runs for too long
    pass

def execute(cpu, instr):
    """Run one already-fetched instruction. Returns False if the CPU should halt."""
    # Split the instruction into its parts
    d = decoder.decode(instr)
    op, funct3, funct7 = d["opcode"], d["funct3"], d["funct7"]
    rd, rs1, rs2 = d["rd"], d["rs1"], d["rs2"]

    # Go to the next instruction unless a branch or jump changes it
    next_pc = (cpu.pc + 4) & constants.MASK32

    # Read the two source registers
    a = cpu.regs.read(rs1)
    b = cpu.regs.read(rs2)

    if op == constants.OP_R:
        if funct3 == 0 and funct7 == 0b0000000:      # add
            cpu.regs.write(rd, a + b)
        elif funct3 == 0 and funct7 == 0b0100000:    # sub
            cpu.regs.write(rd, a - b)
        else:
            raise IllegalInstruction(f"R-type {instr:#010x} at pc={cpu.pc:#x}")

    elif op == constants.OP_I_ARITH:
        if funct3 == 0:                               # addi
            cpu.regs.write(rd, a + d["imm"])
        else:
            raise IllegalInstruction(f"I-type {instr:#010x} at pc={cpu.pc:#x}")

    elif op == constants.OP_LOAD:
        if funct3 == 2:                               # lw
            # Address is the register plus the immediate
            addr = (a + d["imm"]) & constants.MASK32
            cpu.regs.write(rd, cpu.mem.read_word(addr))
        else:
            raise IllegalInstruction(f"load {instr:#010x} at pc={cpu.pc:#x}")

    elif op == constants.OP_STORE:
        if funct3 == 2:                               # sw
            addr = (a + d["imm"]) & constants.MASK32
            cpu.mem.write_word(addr, b)
        else:
            raise IllegalInstruction(f"store {instr:#010x} at pc={cpu.pc:#x}")

    elif op == constants.OP_BRANCH:
        if funct3 == 0:                               # beq
            taken = (a == b)
        elif funct3 == 1:                             # bne
            taken = (a != b)
        else:
            raise IllegalInstruction(f"branch {instr:#010x} at pc={cpu.pc:#x}")
        if taken:
            # The offset is from the branch instruction's own address
            next_pc = (cpu.pc + d["imm"]) & constants.MASK32

    elif op == constants.OP_JAL:
        # Save the return address, then jump
        cpu.regs.write(rd, (cpu.pc + 4) & constants.MASK32)
        next_pc = (cpu.pc + d["imm"]) & constants.MASK32

    elif op == constants.OP_JALR:
        # Find the target before writing rd in case rd is the same as rs1
        target = ((a + d["imm"]) & constants.MASK32) & ~1
        cpu.regs.write(rd, (cpu.pc + 4) & constants.MASK32)
        next_pc = target

    elif op == constants.OP_SYSTEM:                             # ecall: stop
        return False

    else:
        raise IllegalInstruction(f"opcode {op:#09b} in {instr:#010x} at pc={cpu.pc:#x}")

    # Move the program counter to the next instruction
    cpu.pc = next_pc
    return True


def step(cpu):
    """Fetch and execute one instruction. Returns False if the CPU halted."""
    return execute(cpu, cpu.fetch())


def run(cpu, max_cycles=1_000_000, trace=False):
    """Run until ecall. Returns the number of instructions executed (ecall included)."""
    count = 0
    while True:
        # Stop if the program runs too long
        if count >= max_cycles:
            raise CycleLimitExceeded(f"stopped after {max_cycles} instructions")
        instr = cpu.fetch()
        if trace:
            print(f"pc={cpu.pc:#06x}  instr={instr:#010x}")
        count += 1
        # execute returns False when it reaches ecall
        if not execute(cpu, instr):
            return count
