from enum import Enum, auto


class Parser:
    def __init__(self, inputFileName):
        self.lines = []
        with open(inputFileName, "r") as f:
            self.lines = f.readlines()

        self.i = -1
        self.currentLine = None


    class CommandType(Enum):
        A_INSTRUCTION = auto()
        C_INSTRUCTION = auto()
        L_INSTRUCTION = auto()


    # 입력에 라인이 더 있는가?
    def hasMoreLines(self)->bool:
        return self.i < self.lines.__len__() - 1


    # 공백과 주석은 건너뛴다.
    # 입력에서 다음 명령어를 읽고, 현재 명령어로 만든다.
    # 이 루틴은 hasMoreLines가 참일 때만 호출되어야 한다.
    # 초기에는 현재 명령어는 지정되지 않는다.
    def advance(self):
        self.i += 1
        self.currentLine = self.lines[self.i].strip()
        # if self.lines[self.i].startswith("//") or self.lines[self.i] == "":
        #     return None
        return self.currentLine

    def instructionType(self):
        if self.currentLine == None or "//" in self.currentLine:
            return None
        elif self.currentLine.startswith("@"):
            return self.CommandType.A_INSTRUCTION
        elif "(" in self.currentLine and ")" in self.currentLine:
            return self.CommandType.L_INSTRUCTION
        else:
            return self.CommandType.C_INSTRUCTION

    def symbol(self):
        if self.instructionType() == self.CommandType.L_INSTRUCTION:
            if len(self.currentLine) < 3:
                return ""
            return self.currentLine[1:-1]
        elif self.instructionType() == self.CommandType.A_INSTRUCTION:
            return self.currentLine[1:]
        else:  ## if this is returned, something went wrong...
            return "FAIL FAIL FAIL"


    def dest(self):
        if self.instructionType() == self.CommandType.C_INSTRUCTION:
            if "=" not in self.currentLine:
                return ""

            return self.currentLine.split("=")[0].strip()


    def comp(self):
        if self.instructionType() == self.CommandType.C_INSTRUCTION:
            if "=" not in self.currentLine:
                return self.currentLine.split(";")[0].strip()

            return self.currentLine.split("=")[1].strip()



    def jump(self):
        if self.instructionType() == self.CommandType.C_INSTRUCTION:

            if ";" not in self.currentLine:
                return ""
            return self.currentLine.split(";")[1].strip()





if __name__ == "__main__":
    parser = Parser("test.asm")
    parser.instructionType()