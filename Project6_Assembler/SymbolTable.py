class SymbolTable:
    def __init__(self):
        self.symbolTable = self.initSymbolTable()


    def initSymbolTable(self):
        symbolTable = {}

        # Registers
        for i in range(0, 15+1):
            registerName = "R" + str(i)
            symbolTable[registerName] = i

        # for vm
        symbolTable["SP"] = 0
        symbolTable["LCL"] = 1
        symbolTable["ARG"] = 2
        symbolTable["THIS"] = 3
        symbolTable["THAT"] = 4

        # Screen, Keyboard
        symbolTable["SCREEN"] = 16384
        symbolTable["KBD"] = 24576

        return symbolTable



    def addEntry(self, symbol:str, address:int):
        self.symbolTable[symbol] = address


    def contains(self, symbol:str):
        return symbol in self.symbolTable


    def getAddress(self, symbol:str)->int:
        return self.symbolTable[symbol]


if __name__ == "__main__":
    symbolTable = SymbolTable()
    print(symbolTable.symbolTable)