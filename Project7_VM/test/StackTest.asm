// C_PUSH constant 17
@17
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 17
@17
D=A
@SP
A=M
M=D
@SP
M=M+1
// eq
@SP
AM=M-1
D=M
A=A-1
D=M-D
@EQ.1
D;JEQ
@SP
A=M-1
M=0
@END_EQ.1
0;JMP
(EQ.1)
@SP
A=M-1
M=-1
(END_EQ.1)
// C_PUSH constant 17
@17
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 16
@16
D=A
@SP
A=M
M=D
@SP
M=M+1
// eq
@SP
AM=M-1
D=M
A=A-1
D=M-D
@EQ.2
D;JEQ
@SP
A=M-1
M=0
@END_EQ.2
0;JMP
(EQ.2)
@SP
A=M-1
M=-1
(END_EQ.2)
// C_PUSH constant 16
@16
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 17
@17
D=A
@SP
A=M
M=D
@SP
M=M+1
// eq
@SP
AM=M-1
D=M
A=A-1
D=M-D
@EQ.3
D;JEQ
@SP
A=M-1
M=0
@END_EQ.3
0;JMP
(EQ.3)
@SP
A=M-1
M=-1
(END_EQ.3)
// C_PUSH constant 892
@892
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 891
@891
D=A
@SP
A=M
M=D
@SP
M=M+1
// lt
@SP
AM=M-1
D=M
A=A-1
D=M-D
@LT.1
D;JLT
@SP
A=M-1
M=0
@END_LT.1
0;JMP
(LT.1)
@SP
A=M-1
M=-1
(END_LT.1)
// C_PUSH constant 891
@891
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 892
@892
D=A
@SP
A=M
M=D
@SP
M=M+1
// lt
@SP
AM=M-1
D=M
A=A-1
D=M-D
@LT.2
D;JLT
@SP
A=M-1
M=0
@END_LT.2
0;JMP
(LT.2)
@SP
A=M-1
M=-1
(END_LT.2)
// C_PUSH constant 891
@891
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 891
@891
D=A
@SP
A=M
M=D
@SP
M=M+1
// lt
@SP
AM=M-1
D=M
A=A-1
D=M-D
@LT.3
D;JLT
@SP
A=M-1
M=0
@END_LT.3
0;JMP
(LT.3)
@SP
A=M-1
M=-1
(END_LT.3)
// C_PUSH constant 32767
@32767
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 32766
@32766
D=A
@SP
A=M
M=D
@SP
M=M+1
// gt
@SP
AM=M-1
D=M
A=A-1
D=M-D
@GT.1
D;JGT
@SP
A=M-1
M=0
@END_GT.1
0;JMP
(GT.1)
@SP
A=M-1
M=-1
(END_GT.1)
// C_PUSH constant 32766
@32766
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 32767
@32767
D=A
@SP
A=M
M=D
@SP
M=M+1
// gt
@SP
AM=M-1
D=M
A=A-1
D=M-D
@GT.2
D;JGT
@SP
A=M-1
M=0
@END_GT.2
0;JMP
(GT.2)
@SP
A=M-1
M=-1
(END_GT.2)
// C_PUSH constant 32766
@32766
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 32766
@32766
D=A
@SP
A=M
M=D
@SP
M=M+1
// gt
@SP
AM=M-1
D=M
A=A-1
D=M-D
@GT.3
D;JGT
@SP
A=M-1
M=0
@END_GT.3
0;JMP
(GT.3)
@SP
A=M-1
M=-1
(END_GT.3)
// C_PUSH constant 57
@57
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 31
@31
D=A
@SP
A=M
M=D
@SP
M=M+1
// C_PUSH constant 53
@53
D=A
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
// C_PUSH constant 112
@112
D=A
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
// neg
@SP
A=M-1
M=-M
// and
@SP
AM=M-1
D=M
A=A-1
M=D&M
// C_PUSH constant 82
@82
D=A
@SP
A=M
M=D
@SP
M=M+1
// or
@SP
AM=M-1
D=M
A=A-1
M=D|M
// not
@SP
A=M-1
M=!M
(END)
@END
0;JMP