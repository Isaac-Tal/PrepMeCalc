// PrepMeCalc: Percentage Toolkit (prgmPERCENT)
// Finds a percentage, a rate or a whole, and undoes a percent increase or decrease.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z      chosen tool, 1 to 5
// P      percent      A,B  the amounts entered
// X=N/D  the answer   G    common factor for the exact form
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("PERCENTAGES","P% OF A",A,"A IS ?% OF B",B,"A IS P% OF ?",C,"UNDO INCREASE",D,"UNDO DECREASE",E,"MAIN MENU",9)
Lbl A
1→Z
Goto 2
Lbl B
2→Z
Goto 2
Lbl C
3→Z
Goto 2
Lbl D
4→Z
Goto 2
Lbl E
5→Z

Lbl 2
ClrHome
1→P
1→B
If Z=1
Disp "P% OF A"
If Z=2
Disp "A IS ?% OF B"
If Z=3
Disp "A IS P% OF ?"
If Z=4
Disp "BEFORE A RISE"
If Z=5
Disp "BEFORE A DROP"
If Z≠2
Input "PERCENT=",P
If Z<4
Input "A=",A
If Z≥4
Input "FINAL VALUE=",A
If Z=2
Input "B=",B
ClrHome
{P,A,B}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, a product or quotient could overflow.
If max(abs(ʟPM))≥1ᴇ30 or min(abs(ʟPM)+(ʟPM=0))≤1ᴇ⁻30
Goto 7
If Z≥4 and P<0 or Z=5 and P>100
Goto 5

100A→N
P→D
If Z=1
Then
  PA→N
  100→D
End
If Z=2
B→D
If Z=4
100+P→D
If Z=5
100-P→D
If D=0 and N=0
Goto 4
If D=0
Goto 3
N/D→X
If Z=1
Disp "P% OF A=",X,"A PLUS P%=",A+X,"A MINUS P%=",A-X
If Z=2
Disp "PERCENT=",X
If Z=3
Disp "WHOLE=",X
If Z≥4
Disp "ORIGINAL=",X,"CHANGE=",A-X

// Exact form of X=N/D: only if the decimal does not end and the fraction is small.
If fPart(1ᴇ6X)=0
Goto 8
1000abs(N)→N
1000abs(D)→D
If max(fPart({N,D}))>0 or max(N,D)≥1ᴇ12
Goto 8
gcd(N,D)→G
If D/G≥1ᴇ4 or N/G≥1ᴇ5
Goto 8
Pause
ClrHome
Disp "EXACT ANSWER=",X►Frac
Goto 8
Lbl 4
Disp "INFINITELY MANY","SOLUTIONS"
Goto 8
Lbl 3
Disp "NO SOLUTION"
Goto 8
Lbl 5
Disp "PERCENT MUST BE","0 OR MORE, AND A","DROP IS AT MOST","100"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("PERCENTAGES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
