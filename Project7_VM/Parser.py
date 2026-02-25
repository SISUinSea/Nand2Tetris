from Project7_VM.constants import C_Type

class Parser:
    def __init__(self, filename):
        self.vm_commands = []
        with open("./test/"+filename, 'r') as f:
            for line in f:
                clean_line = line.strip()

                if not clean_line or clean_line.startswith('//'):
                    continue

                command = clean_line.split("//")[0].strip()
                self.vm_commands.append(command)
        self.current_index = -1
        self.current_vm_command = None
        self.command_tokens = [] # current_vm_command.split()


    def hasMoreLines(self)->bool:
        return self.current_index < len(self.vm_commands) - 1


    def advance(self):
        self.current_index += 1
        self.current_vm_command = self.vm_commands[self.current_index]
        print(self.current_vm_command)
        self.command_tokens = self.current_vm_command.split()


    # return C_Type of self.current_vm_command
    # todo. dictionary using refactoring
    def commandType(self):
        if (self.current_vm_command == 'add' or
            self.current_vm_command == 'sub' or
            self.current_vm_command == 'neg' or
            self.current_vm_command == 'eq' or
            self.current_vm_command == 'gt' or
            self.current_vm_command == 'lt' or
            self.current_vm_command == 'and' or
            self.current_vm_command == 'or' or
            self.current_vm_command == 'not'):
            return C_Type.C_ARITHMETIC
        elif self.command_tokens[0] == 'push':
            return C_Type.C_PUSH
        elif self.command_tokens[0] == 'pop':
            return C_Type.C_POP
        elif self.command_tokens[0] == 'label':
            return C_Type.C_LABEL
        elif self.command_tokens[0] == 'goto':
            return C_Type.C_GOTO
        elif self.command_tokens[0] == 'if-goto':  ## todo.정확한 조건인지 확인 필요. 명세가 없는 임의구현
            return C_Type.C_IF
        elif self.command_tokens[0] == 'function':
            return C_Type.C_FUNCTION
        elif self.command_tokens[0] == 'return':
            return C_Type.C_RETURN
        elif self.command_tokens[0] == 'call':
            return C_Type.C_CALL
        return None


    def arg1(self):
        if self.commandType() == C_Type.C_ARITHMETIC:
            return self.command_tokens[0]
        return self.command_tokens[1]


    def arg2(self):
        if len(self.command_tokens) <= 2:
            return None
        return int(self.command_tokens[2])


