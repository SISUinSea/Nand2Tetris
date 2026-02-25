// C_PUSH constant 111
@111
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 333
@333
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 888
@888
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_POP static 8
@SP
M=M-1
@SP
A=M
D=M
@StaticTest.vm.8
M=D
// C_POP static 3
@SP
M=M-1
@SP
A=M
D=M
@StaticTest.vm.3
M=D
// C_POP static 1
@SP
M=M-1
@SP
A=M
D=M
@StaticTest.vm.1
M=D
// C_PUSH static 3
@StaticTest.vm.3
D=M
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH static 1
@StaticTest.vm.1
D=M
@SP
A=M
M=D
@SP
M=M+1
// sub
@SP
AM=M-1
D=M
A=A-1
M=M-D
// C_PUSH static 8
@StaticTest.vm.8
D=M
@SP
A=M
M=D
@SP
M=M+1
// add
@SP
AM=M-1
D=M
A=A-1
M=D+M
(END)
@END
0;JMP