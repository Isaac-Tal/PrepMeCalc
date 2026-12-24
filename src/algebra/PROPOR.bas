// PrepMeCalc: Proportion Solver (prgmPROPOR)
// Finds the missing value in A/B=C/D, or checks whether two ratios are equal.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,C,D  the four values          K  position of the missing one, 0 to check
// The missing value is always PQ/R, where R sits across from it.
// X        answer

Lbl 1
ClrHome
1→A
1→B
1→C
1→D
Menu("A/B = C/D","FIND A",2,"FIND B",3,"FIND C",4,"FIND D",5,"CHECK IF EQUAL",6)
Lbl 2
1→K
Goto 7
Lbl 3
2→K
Goto 7
Lbl 4
3→K
Goto 7
Lbl 5
4→K
Goto 7
Lbl 6
0→K
Lbl 7
Disp "A/B = C/D"
If K≠1
Input "A=",A
If K≠2
Input "B=",B
If K≠3
Input "C=",C
If K≠4
Input "D=",D
If max(abs(imag({A,B,C,D})))>0
Goto A
If B=0 or D=0
Goto B
If max(abs({A,B,C,D}))>1ᴇ25 or max({A,B,C,D}≠0 and abs({A,B,C,D})<1ᴇ⁻25)
Goto C
ClrHome
If K=0
Goto D
If K=1
Then
  B→P
  C→Q
  D→R
End
If K=2
Then
  A→P
  D→Q
  C→R
End
If K=3
Then
  A→P
  D→Q
  B→R
End
If K=4
Then
  B→P
  C→Q
  A→R
End
// A missing denominator: 0/B=0/D works for every B, and 0 on one side only never works.
If (K=2 or K=4) and A=0 and C=0
Goto E
If (K=2 or K=4) and (A=0 or C=0)
Goto F
PQ/R→X
Disp sub("ABCD",K,1)+"=",X
If fPart(X)=0 or max(abs(fPart({P,Q,R})))>0 or abs(R)>9999
Goto 8
Pause
ClrHome
Disp "EXACT ANSWER",sub("ABCD",K,1)+"=",X►Frac
Goto 8

Lbl D
AD→P
BC→Q
If abs(P-Q)≤1ᴇ⁻13*abs(P)
Disp "EQUAL RATIOS"
If abs(P-Q)>1ᴇ⁻13*abs(P)
Disp "NOT EQUAL"
Disp "A*D=",P,"B*C=",Q
Goto 8

Lbl E
Disp "INFINITELY MANY","SOLUTIONS","(ANY EXCEPT 0)"
Goto 8
Lbl F
Disp "NO SOLUTION"
Goto 8
Lbl A
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl B
ClrHome
Disp "B AND D CANNOT","BE 0"
Goto 8
Lbl C
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
Menu("PROPORTIONS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
