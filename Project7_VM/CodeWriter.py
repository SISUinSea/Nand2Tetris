from Project7_VM.constants import C_Type

class CodeWriter:
    SEGMENT_MAP = {
        "local": "LCL",
        "argument": "ARG",
        "this": "THIS",
        "that": "THAT",
        "temp": 5
    }

    POINTER_MAP = ["THIS", "THAT"]

    BINARY_ROUTINE = [
        "@SP",
        "AM=M-1",
        "D=M",
        "A=A-1"
    ]
    BINARY_INSTRUCTION = {
        "add": "M=D+M",
        "sub": "M=M-D",
        "and": "M=D&M",
        "or": "M=D|M",
    }

    def __init__(self, filename):
        self.output_filename = "./test/" + filename.split(".")[0] + ".asm"
        self.filename= filename
        self.result_assembly_codes = []
        self.eq_count = 0
        self.gt_count = 0
        self.lt_count = 0

    def writeArithmetic(self, command:str):
        self.result_assembly_codes.append(f"// {command}")
        if command == "neg" or command == "not":
            self.result_assembly_codes.extend(self._not_neg_to_asm(command))
        elif (command == "add" or command == "sub" or
            command == "and" or command == "or"):
            self.result_assembly_codes.extend(self._binary_to_asm(command))
        elif command == "eq":
            self.result_assembly_codes.extend(self._eq_to_asm(command))
        elif command == "gt":
            self.result_assembly_codes.extend(self._gt_to_asm(command))
        elif command == "lt":
            self.result_assembly_codes.extend(self._lt_to_asm(command))


    def writePushPop(self, command:C_Type, segment:str, index:int):
        self.result_assembly_codes.append(f"// {command.name} {segment} {index}")
        if command == C_Type.C_PUSH:
            if (segment == "this" or segment == "that" or
                segment == "local" or segment == "argument"):
                self.result_assembly_codes.extend(self._push_local_i_to_asm(command, segment, index))
            elif segment == "temp":
                self.result_assembly_codes.extend(self._push_temp_i_to_asm(command, segment, index))
            elif segment == "constant":
                self.result_assembly_codes.extend(self._push_constant_i_to_asm(command, segment, index))
            elif segment == "static":
                self.result_assembly_codes.extend(self._push_static_i_to_asm(command, segment, index))
            elif segment == "pointer":
                self.result_assembly_codes.extend(self._push_pointer_i_to_asm(command, segment, index))
        elif command == C_Type.C_POP:
            if (segment == "this" or segment == "that" or
                segment == "local" or segment == "argument"):
                self.result_assembly_codes.extend(self._pop_local_i_to_asm(command, segment, index))
            elif segment == "temp":
                self.result_assembly_codes.extend(self._pop_temp_i_to_asm(command, segment, index))
            elif segment == "static":
                self.result_assembly_codes.extend(self._pop_static_i_to_asm(command, segment, index))


    def writeEndLoop(self):
        assembly_code = [
            "(END)",
            "@END",
            "0;JMP"
        ]
        self.result_assembly_codes.extend(assembly_code)


    def flush(self):
        with open(self.output_filename, "w") as f:
            f.write("\n".join(self.result_assembly_codes))

    # =================================================================================
    # push
    def _push_local_i_to_asm(self, command:C_Type, segment:str, index:int):
        assembly_codes = [
            f"@{self.SEGMENT_MAP[segment]}",    # @LCL
            "D=M",                              # D=M
            f"@{index}",                        # @i
            "A=D+A",                            # A=D+A
            "D=M",                              # D=M
            *self._push_D_to_stack(),
            *self._increaseSP()
        ]
        return assembly_codes

    def _push_pointer_i_to_asm(self, command:C_Type, segment:str, index:int):
        return [
            f"@{self.POINTER_MAP[index]}",
            "D=M",
            *self._push_D_to_stack(),
            *self._increaseSP()

        ]

    def _push_temp_i_to_asm(self, command:C_Type, segment:str, index:int):
        assembly_codes = [
            f"@{self.SEGMENT_MAP[segment]}",
            "D=A",
            f"@{index}",
            "D=D+A",
            "A=D",
            "D=M",
            *self._push_D_to_stack(),
            *self._increaseSP()
        ]
        return assembly_codes

    def _push_constant_i_to_asm(self, command:C_Type, segment:str, index:int):
        assembly_codes = [
            f"@{index}",
            "D=A",
            *self._push_D_to_stack(),
            *self._increaseSP()
        ]
        return assembly_codes

    def _push_static_i_to_asm(self, command:C_Type, segment:str, index:int):
        assembly_codes = [
            f"@{self.filename}.{index}",
            "D=M",
            *self._push_D_to_stack(),
            *self._increaseSP()
        ]
        return assembly_codes


    def _push_D_to_stack(self):
        return [
            "@SP",
            "A=M",
            "M=D"
        ]
    def _increaseSP(self):
        return [
            "@SP",
            "M=M+1"
        ]

    # ========================================================================
    # pop
    def _pop_local_i_to_asm(self, command:C_Type, segment:str, index:int):
        return [
            *self._decreaseSP(),
            f"@{self.SEGMENT_MAP[segment]}",
            "D=M",
            f"@{index}",
            "D=D+A",
            *self._save_at_R13(),
            *self._save_popped_value(),
            "@R13",
            "A=M",
            "M=D"
        ]

    def _pop_temp_i_to_asm(self, command:C_Type, segment:str, index:int):
        return [
            *self._decreaseSP(),
            f"@{self.SEGMENT_MAP[segment]}",
            "D=A",
            f"@{index}",
            "D=D+A",
            *self._save_at_R13(),
            *self._save_popped_value(),
            "@R13",
            "A=M",
            "M=D"
        ]

    def _pop_static_i_to_asm(self, command:C_Type, segment:str, index:int):
        return [
            *self._decreaseSP(),
            "@SP",
            "A=M",
            "D=M",
            f"@{self.filename}.{index}",
            "M=D"
        ]

    def _pop_pointer_i_to_asm(self, command:C_Type, segment:str, index:int):
        return [
            *self._decreaseSP(),
            "D=M",
            f"@{self.POINTER_MAP[index]}",
            "M=D"
        ]

    def _decreaseSP(self):
        return [
            "@SP",
            "M=M-1"
        ]

    def _save_at_R13(self):
        return [
            "@R13",
            "M=D"
        ]

    def _save_popped_value(self):
        return [
            "@SP",
            "A=M",
            "D=M"
        ]


    # ==================================================================================================================
    # ARITHMETIC
    def _not_neg_to_asm(self, command:str):
        return [
            "@SP",
            "A=M-1",
            "M=-M" if command == "neg" else "M=!M"
        ]

    def _binary_to_asm(self, command:str):
        return [
            *self.BINARY_ROUTINE,
            self.BINARY_INSTRUCTION[command],
        ]

    def _eq_to_asm(self, command:str):
        self.eq_count+=1
        true_label = f"EQ.{self.eq_count}"
        end_label = f"END_EQ.{self.eq_count}"
        return [
            "@SP",
            "AM=M-1",
            "D=M",
            "A=A-1",
            "D=M-D",
            f"@{true_label}",
            "D;JEQ",
            "@SP",
            "A=M-1",
            "M=0",
            f"@{end_label}",
            "0;JMP",
        f"({true_label})",
            "@SP",
            "A=M-1",
            "M=-1",
        f"({end_label})"

        ]

    def _gt_to_asm(self, command:str):
        self.gt_count += 1
        true_label = f"GT.{self.gt_count}"
        end_label = f"END_GT.{self.gt_count}"
        return [
            "@SP",
            "AM=M-1",
            "D=M",
            "A=A-1",
            "D=M-D",
            f"@{true_label}",
            "D;JGT",
            "@SP",
            "A=M-1",
            "M=0",
            f"@{end_label}",
            "0;JMP",
        f"({true_label})",
            "@SP",
            "A=M-1",
            "M=-1",
        f"({end_label})"
        ]

    def _lt_to_asm(self, command:str):
        self.lt_count += 1
        true_label = f"LT.{self.lt_count}"
        end_label = f"END_LT.{self.lt_count}"
        return [
            "@SP",
            "AM=M-1",
            "D=M",
            "A=A-1",
            "D=M-D",
            f"@{true_label}",
            "D;JLT",
            "@SP",
            "A=M-1", ## 아무리 재사용성이 거의 없어도 모듈화는 중요하다..... ㅠㅠㅠ
            "M=0",
            f"@{end_label}",
            "0;JMP",
        f"({true_label})",
            "@SP",
            "A=M-1",
            "M=-1",
        f"({end_label})"
        ]