// PrepMeCalc: Inequality Solver (prgmINEQUAL)
// Solves AX+B<C and AX²+BX+C<0, with any of the signs < ≤ ≥ >.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// K      sign: 1 is <, 2 is ≤, 3 is ≥, 4 is >. Turning it around gives 5-K.
// J      1 linear, 2 quadratic
// A,B,C  numbers as entered         D  discriminant
// X,Y    boundary values, X≤Y       P,Q,T are working values.

Lbl 1
Menu("INEQUALITIES","AX+B AND C",2,"AX²+BX+C AND 0",3)
Lbl 2
1→J
Goto 4
Lbl 3
2→J
Lbl 4
Menu("WHICH SIGN?","<",A,"≤",B,"≥",C,">",D)
Lbl A
1→K
Goto 5
Lbl B
2→K
Goto 5
Lbl C
3→K
Goto 5
Lbl D
4→K
Lbl 5
ClrHome
If J=1
Disp "AX+B"+sub("<≤≥>",K,1)+"C"
If J=2
Disp "AX²+BX+C"+sub("<≤≥>",K,1)+"0"
Input "A=",A
Input "B=",B
Input "C=",C
If max(abs(imag({A,B,C})))>0
Goto 6
If max(abs({A,B,C}))>1ᴇ25 or (A≠0 and abs(A)<1ᴇ⁻25)
Goto 7
ClrHome
If J=2 and A≠0
Goto Q

// Linear: PX (sign) Q
A→P
C-B→Q
If abs(Q)≤1ᴇ⁻13*(abs(B)+abs(C))
0→Q
If J=2
Then
  Disp "A=0, SO THIS IS","LINEAR: BX+C"
  B→P
  ⁻C→Q
End
If P≠0 and abs(P)<1ᴇ⁻25
Goto 7
If P=0
Goto E
If P<0
5-K→K
Q/P→X
Disp "X"+sub("<≤≥>",K,1),X
If fPart(X)=0 or max(abs(fPart({P,Q})))>0 or abs(P)>9999
Goto 8
Pause
ClrHome
Disp "EXACT ANSWER","X"+sub("<≤≥>",K,1),X►Frac
Goto 8

// No X left: 0 (sign) Q is always true or never true.
Lbl E
If (K=1 and Q>0) or (K=2 and Q≥0) or (K=3 and Q≤0) or (K=4 and Q<0)
Goto F
Disp "NO SOLUTION"
Goto 8
Lbl F
Disp "ALL REAL NUMBERS"
Goto 8

// Quadratic: make A positive, so the expression is negative between the roots.
Lbl Q
If A<0
Then
  5-K→K
  ⁻A→A
  ⁻B→B
  ⁻C→C
End
B²-4AC→D
If abs(D)≤1ᴇ⁻12*(B²+abs(4AC))
0→D
If D>0
Goto G
⁻B/(2A)→X
If D=0 and K=2
Disp "ONLY ONE VALUE","X=",X
If D=0 and K=4
Disp "ALL REAL NUMBERS","EXCEPT X=",X
If K=3 or (D<0 and K=4)
Disp "ALL REAL NUMBERS"
If K=1 or (D<0 and K=2)
Disp "NO SOLUTION"
Goto 8
Lbl G
⁻(B+√(D))/2→T
If B<0
(√(D)-B)/2→T
min(T/A,C/T)→X
max(T/A,C/T)→Y
If K≤2
Disp "X"+sub("><≥≤",2K-1,1),X,"AND X"+sub("><≥≤",2K,1),Y
If K≥3
Disp "X"+sub("≤≥<>",2K-5,1),X,"OR X"+sub("≤≥<>",2K-4,1),Y
// The roots are fractions when A, B and C are whole and √(D) is too.
If max(abs(fPart({A,B,C})))>0 or max({A,D})>1ᴇ9
Goto 8
If fPart(√(D))≠0 or max(abs(fPart({X,Y})))=0 or 2A>9999
Goto 8
Pause
ClrHome
Disp "EXACT BOUNDARIES","X1=",X►Frac
Disp "X2=",Y►Frac
Goto 8

Lbl 6
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
Menu("INEQUALITIES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
