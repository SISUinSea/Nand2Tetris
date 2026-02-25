from Project6_Assembler.code import Code
from Project6_Assembler.parser import Parser

# filename = input('Enter a file name: ')
filename="test.asm"
parser = Parser(filename)
code = Code()
while (parser.hasMoreLines()):
    command = parser.advance()
    print(command)
    if parser.instructionType() == parser.CommandType.A_INSTRUCTION or parser.instructionType() == parser.CommandType.L_INSTRUCTION:
        print(parser.symbol())

    elif parser.instructionType() == parser.CommandType.C_INSTRUCTION:
        dest = parser.dest()
        comp = parser.comp()
        jump = parser.jump()
        print(code.dest(dest), code.comp(comp), code.jump(jump))
