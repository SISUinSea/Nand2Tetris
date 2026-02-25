from Project7_VM.CodeWriter import CodeWriter
from Project7_VM.Parser import Parser
from Project7_VM.constants import C_Type

filename = input("Enter a file name to translate> ")
filename = filename

parser = Parser(filename)
code_writer = CodeWriter(filename)

while parser.hasMoreLines():
    parser.advance()
    c_type = parser.commandType()
    if c_type in [C_Type.C_PUSH, C_Type.C_POP]:
        code_writer.writePushPop(c_type, parser.arg1(), parser.arg2())
    elif c_type == C_Type.C_ARITHMETIC:
        print("ARITHMETIC executed parser.arg1()", parser.arg1())
        code_writer.writeArithmetic(parser.arg1())
    else:
        print(f"Warning: Unknown command type for '{parser.current_vm_command}'")
code_writer.writeEndLoop()
code_writer.flush()
