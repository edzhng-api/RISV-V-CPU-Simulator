"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    This is the main file for my CPU simulator. It asks for a number n,
    makes a program that finds the nth Fibonacci number, and runs it on my
    simulated CPU. It prints the program, then prints each instruction as it
    runs along with the registers that changed, and then the final answer.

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
    # Makes a program that finds the nth Fibonacci number and leaves it in x1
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

# Runs the program and prints each instruction as it runs
# The parameter is named machine so it does not hide the cpu module
def trace_run(machine, max_cycles=1000000):
    count = 0                                   # instructions run so far
    while True:
        # Stop if the program runs too long
        if count >= max_cycles:
            raise cpu.CycleLimitExceeded(f"stopped after {max_cycles} instructions")

        pc = machine.pc                           # address of this instruction
        instr = machine.fetch()
        before = list(machine.regs.regs)          # copy of all 32 registers

        # Get the text for this instruction
        text = "ecall" if instr == risc_v_helpers.ECALL else disassembler.disassemble_word(instr)
        keep_going = cpu.execute(machine, instr)
        count += 1

        # List only the registers that changed
        changes = [
             f"x{i}: {cpu.to_signed(before[i])} -> {cpu.to_signed(machine.regs.regs[i])}"
             for i in range(32)
            if machine.regs.regs[i] != before[i]
            ]

        # Print one line for this instruction
        change_text = ", ".join(changes) if changes else "no register change"
        print(f"{count:>4}  {pc:#06x}  {text:<18} {change_text}")

        if not keep_going:
            return count

def main():
    # Ask for a number and make sure it is a positive whole number
    num = input("Enter a positive whole number to find Fibonnaci sum: ")
    while "." in num or int(num) < 0:
        print("Enter a valid number.")
        num = input("Enter a number to find Fibonnaci sum: ")
    program = fibonnaci(int(num))

    # Print the program as assembly text
    print("Program listing:")
    for i, word in enumerate(program):
        text = "ecall" if word == risc_v_helpers.ECALL else disassembler.disassemble_word(word)
        print(f"  {4*i:#06x}  {word:#010x}  {text}")

    # Print the decoded parts of the first instruction
    print("\nDecoded fields of the first instruction:")
    print(decoder.decode(program[0]))

    # Make the CPU and load the program into memory
    machine = cpu.CPU()
    machine.mem.load_program(program)

    # Run the program
    print("\nTrace (registers that changed after each instruction):")
    total = trace_run(machine)

    # The answer is in x1
    print(f"\n{total} instructions executed. fib({num}) = x1 = {machine.regs.read(1)}")


if __name__ == "__main__":
    main()