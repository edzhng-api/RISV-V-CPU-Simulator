"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Replace this line with a description of your program.

Assignment Information:
    Assignment:     Final Project - CPU Simulator
    Team ID:        ### - ## (e.g. LC1 - 01; for section LC1, team 01)
    Author:         Edison Zheng, zhen1058@purdue.edu
    Date:           11/24/2026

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

import cpu, decoder, disassembler, risc_v_helpers

def fibonnaci(n):
    return [
        risc_v_helpers.addi(1, 0, 0),     # 0x00: a = 0
        risc_v_helpers.addi(2, 0, 1),     # 0x04: b = 1
        risc_v_helpers.addi(3, 0, n),     # 0x08: counter = n
        risc_v_helpers.beq(3, 0, 24),     # 0x0C: loop: if counter == 0, jump to end (0x24)
        risc_v_helpers.add(4, 1, 2),      # 0x10: temp = a + b
        risc_v_helpers.addi(1, 2, 0),     # 0x14: a = b
        risc_v_helpers.addi(2, 4, 0),     # 0x18: b = temp
        risc_v_helpers.addi(3, 3, -1),    # 0x1C: counter -= 1
        risc_v_helpers.jal(0, -20),       # 0x20: jump back to loop (0x0C): 0x0C - 0x20 = -20
        risc_v_helpers.ECALL,             # 0x24: end: stop
    ]

def trace_run(cpu, max_cycles=1000000):
    pc = cpu.pc
    instr = cpu.fetch()
    before = list(cpu.regs.regs)          # snapshot of all 32 registers

    text = "ecall" if instr == risc_v_helpers.ECALL else disassembler.disassemble_word(instr)
    keep_going = cpu.execute(cpu, instr)
    count += 1

    changes = [
         f"x{i}: {cpu.to_signed(before[i])} -> {cpu.to_signed(cpu.regs.regs[i])}"
         for i in range(32)
        if cpu.regs.regs[i] != before[i]
        ]
    
    change_text = ", ".join(changes) if changes else "no register change"
    print(f"{count:>4}  {pc:#06x}  {text:<18} {change_text}")
    
    if not keep_going:
        return count

def main():
    """Write your code here (and delete this line)."""


if __name__ == "__main__":
    main()
