// C_PUSH constant 123
@123
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_POP temp 6
@SP
M=M-1
@5
D=A
@6
D=D+A
@R13
M=D
@SP
A=M
D=M
@R13
A=M
M=D
(END)
@END
0;JMP