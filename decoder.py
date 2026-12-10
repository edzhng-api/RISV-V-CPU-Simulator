"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    This file takes a 32-bit instruction number and breaks it into its
    parts, like the opcode, the registers, and the immediate. The decode
    function puts all of the parts into a dictionary so the other files can use them.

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
import constants


def bits(value, high, low):
    """Return bits [high:low] of value, as a number starting at bit 0."""
    # How many bits are in the slice
    width = high - low + 1
    # Shift the slice down and keep only those bits
    return (value >> low) & ((1 << width) - 1)


def sign_extend(value, width):
    """Treat `value` as a `width`-bit two's complement number."""
    # If the top bit is 1 the number is negative
    if value & (1 << (width - 1)):
        return value - (1 << width)
    return value


def imm_i(instr):
    # I-type immediate (addi, lw, jalr)
    # imm[11:0] = instr[31:20]
    return sign_extend(bits(instr, 31, 20), 12)


def imm_s(instr):
    # S-type immediate (sw)
    # imm[11:5] = instr[31:25], imm[4:0] = instr[11:7]
    raw = (bits(instr, 31, 25) << 5) | bits(instr, 11, 7)
    return sign_extend(raw, 12)


def imm_b(instr):
    # B-type immediate (beq, bne)
    # imm[12] = instr[31], imm[11] = instr[7],
    # imm[10:5] = instr[30:25], imm[4:1] = instr[11:8], imm[0] = 0
    raw = (
        (bits(instr, 31, 31) << 12)
        | (bits(instr, 7, 7) << 11)
        | (bits(instr, 30, 25) << 5)
        | (bits(instr, 11, 8) << 1)
    )
    return sign_extend(raw, 13)


def imm_j(instr):
    # J-type immediate (jal)
    # imm[20] = instr[31], imm[19:12] = instr[19:12], imm[11] = instr[20],
    # imm[10:1] = instr[30:21], imm[0] = 0
    raw = (
        (bits(instr, 31, 31) << 20)
        | (bits(instr, 19, 12) << 12)
        | (bits(instr, 20, 20) << 11)
        | (bits(instr, 30, 21) << 1)
    )
    return sign_extend(raw, 21)


def decode(instr):
    """Split a 32-bit instruction into a dictionary of fields."""
    # These fields are in the same place for every instruction
    fields = {
        "opcode": bits(instr, 6, 0),
        "rd":     bits(instr, 11, 7),
        "funct3": bits(instr, 14, 12),
        "rs1":    bits(instr, 19, 15),
        "rs2":    bits(instr, 24, 20),
        "funct7": bits(instr, 31, 25),
    }

    # The opcode tells which immediate to use
    op = fields["opcode"]
    if op in (constants.OP_I_ARITH, constants.OP_LOAD, constants.OP_JALR):
        fields["imm"] = imm_i(instr)
    elif op == constants.OP_STORE:
        fields["imm"] = imm_s(instr)
    elif op == constants.OP_BRANCH:
        fields["imm"] = imm_b(instr)
    elif op == constants.OP_JAL:
        fields["imm"] = imm_j(instr)

    return fields
