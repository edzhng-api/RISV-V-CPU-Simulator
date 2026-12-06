"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Replace this line with a description of your program.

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

import constants, decoder


def id_instruction(fields):
    # FIX: opcodes such as 0110011 are a SyntaxError in Python (leading zero), and
    # numbers like 1100011 would be read as decimal. The constants.OP_... names are used.
    if fields["opcode"] == constants.OP_R:
        if fields["funct7"] == 0b0100000:
            return "sub"
        else:
            return "add"
    elif fields["opcode"] == constants.OP_I_ARITH:
        return "addi"
    elif fields["opcode"] == constants.OP_LOAD:
        return "lw"
    elif fields["opcode"] == constants.OP_STORE:
        return "sw"
    elif fields["opcode"] == constants.OP_BRANCH:
        if fields["funct3"] == 1:
            return "bne"
        else:
            return "beq"
    elif fields["opcode"] == constants.OP_JAL:
        return "jal"
    else:
        return "unknown"

def reg(n):
    """Register number -> text, e.g. 5 -> 'x5'."""
    return f"x{n}"

def format(name, fields):
    rd, rs1, rs2, imm = fields["rd"], fields["rs1"], fields["rs2"], fields.get("imm")

    if name in ("add", "sub"):
        return f"{name} {reg(rd)}, {reg(rs1)}, {reg(rs2)}"
    if name == "addi":
        return f"{name} {reg(rd)}, {reg(rs1)}, {imm}"
    if name == "lw":
        return f"{name} {reg(rd)}, {imm}({reg(rs1)})"
    if name == "sw":
        return f"{name} {reg(rs2)}, {imm}({reg(rs1)})"
    if name in ("beq", "bne"):
        return f"{name} {reg(rs1)}, {reg(rs2)}, {imm}"
    if name == "jal":
        return f"{name} {reg(rd)}, {imm}"
    return "unknown"

def disassemble_word(instr):
    """Convenience: raw 32-bit instruction -> assembly text."""
    fields = decoder.decode(instr)
    # FIX: the arguments were passed as (fields, name), but format() takes (name, fields)
    return format(id_instruction(fields), fields)