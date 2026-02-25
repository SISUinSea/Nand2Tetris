from Project6_Assembler.SymbolTable import SymbolTable
from Project6_Assembler.code import Code
from Project6_Assembler.parser import Parser

filename = input('Enter a file name: ')
# filename="test.asm"

code = Code()
pass1 = Parser(filename)
symbolTable = SymbolTable()

command_count = 0
while(pass1.hasMoreLines()):
    command = pass1.advance()
    if not (command.startswith("//") or command == "" or pass1.instructionType() == pass1.CommandType.L_INSTRUCTION):
        command_count += 1
    if pass1.instructionType() == pass1.CommandType.L_INSTRUCTION:
        lableName = pass1.symbol()
        value = command_count
        symbolTable.addEntry(lableName, value)

for symbol in symbolTable.symbolTable:
    print(symbol, symbolTable.symbolTable[symbol])



print("pass 2")
pass2 = Parser(filename)
varCount = 0
result = []
while(pass2.hasMoreLines()):
    command = pass2.advance()
    if command.startswith("//") or command == "" or pass2.instructionType() == pass2.CommandType.L_INSTRUCTION:
        continue
    if pass2.instructionType() == pass2.CommandType.C_INSTRUCTION:
        dest = pass2.dest()
        comp = pass2.comp()
        jump = pass2.jump()

        bin_dest = code.dest(dest)
        bin_comp = code.comp(comp)
        bin_jump = code.jump(jump)

        # Write this...
        print(command, "=> ", bin_dest,
        bin_comp,
        bin_jump)
        # ...
        binCommand = "111" + bin_comp + bin_dest + bin_jump

        result.append(binCommand)

    elif pass2.instructionType() == pass2.CommandType.A_INSTRUCTION:
        try:
            address = int(pass2.symbol())
            binCommand = f"0{address:015b}"
            print(f"0{address:015b}")
            result.append(binCommand)
        except ValueError:
            symbol = pass2.symbol()
            if symbol == "ponggame.0":
                print("EXIST!!!!!")
            if symbol not in symbolTable.symbolTable:
                variable = symbol
                varCount += 1
                symbolTable.addEntry(variable, varCount+15)

            print(f"0{symbolTable.symbolTable[symbol]:015b}")
            result.append(f"0{symbolTable.symbolTable[symbol]:015b}")



with open(filename+".hack", "w") as f:
    for line in result:
        f.write(line)
        f.write("\n")
# for line in result:
#     print(line)
