// PrepMeCalc: Linear Equation Solver (prgmLINSOLVE)
// Solves AX+B=C, AX+B=CX+D, A(X+B)=C(X+D), and AX+BY=C for Y when X is known.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,C,D  numbers as entered (X is an input in the last form)
// P,Q      the equation reduced to P*(unknown)=Q
// S,T      sizes of the terms in P and Q, used to spot rounding error
// Y        answer                   K  form number

Lbl 1
ClrHome
0→D
0→X
Menu("LINEAR EQUATION","AX+B=C",2,"AX+B=CX+D",3,"A(X+B)=C(X+D)",4,"AX+BY=C",5)
Lbl 2
Disp "AX+B=C"
Input "A=",A
Input "B=",B
Input "C=",D
0→C
1→K
Goto 6
Lbl 3
Disp "AX+B=CX+D"
2→K
Goto A
Lbl 4
Disp "A(X+B)=C(X+D)"
3→K
Lbl A
Input "A=",A
Input "B=",B
Input "C=",C
Input "D=",D
Goto 6
Lbl 5
Disp "AX+BY=C, FIND Y"
Input "A=",A
Input "B=",B
Input "C=",C
Input "X=",X
4→K

Lbl 6
If max(abs(imag({A,B,C,D,X})))>0
Goto B
If max(abs({A,B,C,D,X}))>1ᴇ25
Goto C
A-C→P
abs(A)+abs(C)→S
D-B→Q
abs(D)+abs(B)→T
If K=3
Then
  CD-AB→Q
  abs(CD)+abs(AB)→T
End
If K=4
Then
  B→P
  abs(B)→S
  C-AX→Q
  abs(C)+abs(AX)→T
End
If abs(P)≤1ᴇ⁻13*S
0→P
If abs(Q)≤1ᴇ⁻13*T
0→Q
If P≠0 and abs(P)<1ᴇ⁻40
Goto C
ClrHome
If P=0
Goto 7
Q/P→Y
If K=4
Disp "Y="
If K≠4
Disp "X="
Disp Y

// Exact fraction, if P and Q can be scaled to whole numbers.
If fPart(Y)=0 or max(abs({P,Q}))≥1ᴇ6
Goto 8
1ᴇ6P→P
1ᴇ6Q→Q
If max(abs(fPart({P,Q})))>0
Goto 8
If abs(P)/gcd(abs(P),abs(Q))>9999
Goto 8
Pause
ClrHome
Disp "EXACT ANSWER"
If K=4
Disp "Y=",Y►Frac
If K≠4
Disp "X=",Y►Frac
Goto 8

Lbl 7
If Q=0
Disp "INFINITELY MANY","SOLUTIONS"
If Q≠0
Disp "NO SOLUTION"
Goto 8
Lbl B
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl C
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
Menu("LINEAR EQUATION","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
