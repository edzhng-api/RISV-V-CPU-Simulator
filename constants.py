"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    This file holds the numbers that the rest of my CPU simulator uses,
    like the 32-bit mask and the opcodes for each instruction. I put them in
    one file so I do not have to type them over and over in other files.

Assignment Information:
    Assignment:     e.g. 7.2.1 Py1 Team 1 (for Python 1 Team task 1)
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
# Keeps a number to 32 bits
MASK32 = 0xFFFFFFFF

# Opcodes from the RISC-V Reference Card
OP_R = 0b0110011        # add, sub
OP_I_ARITH = 0b0010011  # addi
OP_LOAD = 0b0000011     # lw
OP_STORE = 0b0100011    # sw
OP_BRANCH = 0b1100011   # beq, bne
OP_JAL = 0b1101111      # jal
OP_JALR = 0b1100111     # jalr
OP_SYSTEM = 0b1110011   # ecall: used to stop the program
