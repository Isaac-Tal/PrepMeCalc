// PrepMeCalc: Exponent Solver (prgmEXPSOLVE)
// Solves B^X=C, A*B^(CX+D)=E and A^(BX+C)=D^(EX+F) with logarithms.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A to F  numbers as entered
// P,Q     the equation reduced to PX=Q
// S,T     sizes of the terms in P and Q, used to spot rounding error
// I       denominator being tried for an exact fraction

Lbl 1
ClrHome
Menu("EXPONENTS","B^X=C",2,"A*B^(CX+D)=E",3,"TWO BASES",4)
Lbl 2
Disp "B^X=C"
Input "B=",B
Input "C=",E
1→A
1→C
0→D
Goto 5
Lbl 3
Disp "A*B^(CX+D)=E"
Input "A=",A
Input "B=",B
Input "C=",C
Input "D=",D
Input "E=",E
Lbl 5
If max(abs(imag({A,B,C,D,E})))>0
Goto A
If B≤0
Goto B
If max(abs({A,B,C,D,E}))>1ᴇ25 or max({A,B,C}≠0 and abs({A,B,C})<1ᴇ⁻25)
Goto C
ClrHome
// A=0 makes the left side 0. Otherwise E/A must be positive.
If A=0 and E=0
Goto 7
If A=0 or E=0
Goto 6
If AE<0
Goto 6
C*ln(B)→P
ln(E/A)→Q
abs(Q)+abs(D*ln(B))→T
Q-D*ln(B)→Q
abs(P)→S
Goto D

Lbl 4
Disp "A^(BX+C)=","D^(EX+F)"
Input "A=",A
Input "B=",B
Input "C=",C
Input "D=",D
Input "E=",E
ClrHome
Disp "A^(BX+C)=","D^(EX+F)"
Input "F=",F
If max(abs(imag({A,B,C,D,E,F})))>0
Goto A
If min({A,D})≤0
Goto B
If max(abs({A,B,C,D,E,F}))>1ᴇ25
Goto C
ClrHome
B*ln(A)-E*ln(D)→P
abs(B*ln(A))+abs(E*ln(D))→S
F*ln(D)-C*ln(A)→Q
abs(F*ln(D))+abs(C*ln(A))→T

Lbl D
If abs(P)≤1ᴇ⁻12*S
0→P
If abs(Q)≤1ᴇ⁻12*T
0→Q
If P=0 and Q=0
Goto 7
If P=0
Goto 6
If abs(P)<1ᴇ⁻40
Goto C
Q/P→X
// Look for a simple fraction with a denominator up to 12.
0→I
Repeat I=12 or abs(XI-round(XI,0))≤1ᴇ⁻12*abs(XI)
  I+1→I
End
If abs(XI-round(XI,0))≤1ᴇ⁻12*abs(XI)
round(XI,0)/I→X
Disp "X=",X
If fPart(X)=0 or I=12 and abs(XI-round(XI,0))>1ᴇ⁻12*abs(XI)
Goto 8
Pause
ClrHome
Disp "AS A FRACTION","X=",X►Frac
Goto 8

Lbl 6
Disp "NO SOLUTION"
Goto 8
Lbl 7
Disp "INFINITELY MANY","SOLUTIONS"
Goto 8
Lbl A
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl B
ClrHome
Disp "THE BASE MUST BE","GREATER THAN 0"
Goto 8
Lbl C
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
Menu("EXPONENTS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
