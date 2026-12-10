"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    This file builds instruction numbers for me so I do not have to write
    the binary by hand. Each function like add or addi puts the registers and
    the immediate in the right spots of a 32-bit number. It also has ECALL,
    which stops the program.

Assignment Information:
    Assignment:     e.g. 7.2.1 Py1 Team 1 (for Python 1 Team task 1)
    Team ID:        ### - ## (e.g. LC1 - 01; for section LC1, team 01)
    Author:         Edison Zheng, zhen1058@purdue.edu
    Date:           e.g. 01/23/2026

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
# These functions put the fields of each instruction type into a 32-bit number

def r_type(funct7, rs2, rs1, funct3, rd, opcode):
    return (funct7 << 25) | (rs2 << 20) | (rs1 << 15) | (funct3 << 12) | (rd << 7) | opcode

def i_type(imm, rs1, funct3, rd, opcode):
    return ((imm & 0xFFF) << 20) | (rs1 << 15) | (funct3 << 12) | (rd << 7) | opcode

def s_type(imm, rs2, rs1, funct3, opcode):
    return (((imm >> 5) & 0x7F) << 25) | (rs2 << 20) | (rs1 << 15) | (funct3 << 12) | ((imm & 0x1F) << 7) | opcode

def b_type(imm, rs2, rs1, funct3, opcode):
    return (((imm >> 12) & 1) << 31) | (((imm >> 5) & 0x3F) << 25) | (rs2 << 20) | (rs1 << 15) | (funct3 << 12) | (((imm >> 1) & 0xF) << 8) | (((imm >> 11) & 1) << 7) | opcode

def j_type(imm, rd, opcode):
    return (((imm >> 20) & 1) << 31) | (((imm >> 1) & 0x3FF) << 21) | (((imm >> 11) & 1) << 20) | (((imm >> 12) & 0xFF) << 12) | (rd << 7) | opcode

# One function for each instruction

def add(rd, rs1, rs2):
    return r_type(0b0000000, rs2, rs1, 0, rd, 0x33)
def sub(rd, rs1, rs2):
    return r_type(0b0100000, rs2, rs1, 0, rd, 0x33)
def addi(rd, rs1, imm):
    return i_type(imm, rs1, 0, rd, 0x13)
def lw(rd, imm, rs1):
    return i_type(imm, rs1, 2, rd, 0x03)
def sw(rs2, imm, rs1):
    return s_type(imm, rs2, rs1, 2, 0x23)
def beq(rs1, rs2, imm):
    return b_type(imm, rs2, rs1, 0, 0x63)
def bne(rs1, rs2, imm):
    return b_type(imm, rs2, rs1, 1, 0x63)
def jal(rd, imm):
    return j_type(imm, rd, 0x6F)
def jalr(rd, rs1, imm):
    return i_type(imm, rs1, 0, rd, 0x67)

# The ecall instruction, which stops the program
ECALL = 0x00000073
