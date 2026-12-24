// PrepMeCalc: Absolute Value Solver (prgmABSVAL)
// Solves abs(AX+B) compared with C (= < ≤ ≥ >) and abs(AX+B)=CX+D.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// K        1 is <, 2 is ≤, 3 is ≥, 4 is >, 5 is =, 6 is abs(AX+B)=CX+D
// A,B,C,D  numbers as entered
// X,Y      solutions or boundaries, X≤Y
// ʟPM      solutions of abs(AX+B)=CX+D
// I,M,P,Q,S,T are working values.

Lbl 1
Menu("ABSOLUTE VALUE","ABS(AX+B)=C",E,"ABS(AX+B)<C",A,"ABS(AX+B)≤C",B,"ABS(AX+B)>C",D,"ABS(AX+B)≥C",C,"ABS(AX+B)=CX+D",F)
Lbl A
1→K
Goto 2
Lbl B
2→K
Goto 2
Lbl C
3→K
Goto 2
Lbl D
4→K
Goto 2
Lbl E
5→K
Goto 2
Lbl F
6→K
Lbl 2
ClrHome
0→D
If K<6
Disp "ABS(AX+B)"+sub("<≤≥> =",K+(K=5),1)+"C"
If K=6
Disp "ABS(AX+B)=CX+D"
Input "A=",A
Input "B=",B
Input "C=",C
If K=6
Input "D=",D
If max(abs(imag({A,B,C,D})))>0
Goto 6
If max(abs({A,B,C,D}))>1ᴇ25 or max({A,C}≠0 and abs({A,C})<1ᴇ⁻25)
Goto 7
ClrHome
If K=6
Goto H

// No X, or C≤0: compare without solving.
If A=0
Then
  abs(B)→T
  max({K=1 and T<C,K=2 and T≤C,K=3 and T≥C,K=4 and T>C,K=5 and T=C})→M
End
If A=0 and M
Goto 4
If A=0 or C<0 and (K≤2 or K=5) or C=0 and K=1
Goto 5
If C<0 or C=0 and K=3
Goto 4
(⁻B-C)/A→P
(C-B)/A→Q
min(P,Q)→X
max(P,Q)→Y
If C=0 and K=4
Disp "ALL REAL NUMBERS","EXCEPT X=",X
If C=0 and (K=2 or K=5)
Disp "1 SOLUTION","X=",X
If C=0
Goto 3
If K=5
Disp "2 SOLUTIONS","X1=",X,"X2=",Y
If K≤2
Disp "X"+sub("><≥≤",2K-1,1),X,"AND X"+sub("><≥≤",2K,1),Y
If K=3 or K=4
Disp "X"+sub("≤≥<>",2K-5,1),X,"OR X"+sub("≤≥<>",2K-4,1),Y
Lbl 3
If max(abs(fPart({A,B,C})))>0 or max(abs(fPart({X,Y})))=0 or abs(A)>9999
Goto 8
Pause
ClrHome
Disp "EXACT VALUES","X1=",X►Frac
If C≠0
Disp "X2=",Y►Frac
Goto 8
Lbl 4
Disp "ALL REAL NUMBERS"
Goto 8
Lbl 5
Disp "NO SOLUTION"
Goto 8

// abs(AX+B)=CX+D: try AX+B=CX+D (S=1) and AX+B=⁻(CX+D) (S=⁻1).
Lbl H
If C=0 and A=0
Goto J
0→M
DelVar ʟPM
0→dim(ʟPM)
For(S,1,⁻1,⁻2)
  A-SC→P
  SD-B→Q
  If abs(P)≤1ᴇ⁻13*(abs(A)+abs(C))
  0→P
  If abs(Q)≤1ᴇ⁻13*(abs(B)+abs(D))
  0→Q
  If P=0 and Q=0
  1→M
  If P≠0
  Then
    Q/P→T
    // The right side cannot be negative.
    If CT+D≥⁻1ᴇ⁻12*(abs(CT)+abs(D))
    T→ʟPM(1+dim(ʟPM))
  End
End
// The two sides are the same expression wherever CX+D≥0.
If M
Goto I
dim(ʟPM)→T
If T=0
Goto 5
min(ʟPM)→X
max(ʟPM)→Y
If abs(Y-X)≤1ᴇ⁻12*max(abs({X,Y}))
1→T
If T=1
Disp "1 SOLUTION","X=",X
If T=2
Disp "2 SOLUTIONS","X1=",X,"X2=",Y
If max(abs(fPart({A,B,C,D})))>0 or max(abs(fPart({X,Y})))=0 or abs(A)+abs(C)>9999
Goto 8
Pause
ClrHome
Disp "EXACT VALUES","X1=",X►Frac
If T=2
Disp "X2=",Y►Frac
Goto 8
Lbl I
Disp "INFINITELY MANY","SOLUTIONS"
If C>0
Disp "X≥",⁻D/C
If C<0
Disp "X≤",⁻D/C
Goto 8
Lbl J
If abs(B)-D=0
Goto 4
Goto 5

Lbl 6
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("ABSOLUTE VALUE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
