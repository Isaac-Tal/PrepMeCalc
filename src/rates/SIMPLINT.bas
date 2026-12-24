// PrepMeCalc: Simple Interest (prgmSIMPLINT)
// Solves I=PRT/100 for the interest, principal, rate or time, and shows the total.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z        unknown: 1 interest, 2 principal, 3 rate, 4 time
// I,P,R,T  interest, principal, rate in percent per year, years
// X=N/D    the answer        G  common factor for the exact form
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("SIMPLE INTEREST","INTEREST",A,"PRINCIPAL",B,"RATE",C,"TIME",D,"MAIN MENU",9)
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

Lbl 2
ClrHome
1→I
1→P
1→R
1→T
Disp "I=PRT/100"
If Z≠1
Input "INTEREST=",I
If Z≠2
Input "PRINCIPAL=",P
If Z≠3
Input "RATE % /YR=",R
If Z≠4
Input "YEARS=",T
ClrHome
{I,P,R,T}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, a product or quotient could overflow.
If max(abs(ʟPM))≥1ᴇ30 or min(abs(ʟPM)+(ʟPM=0))≤1ᴇ⁻30
Goto 7
If min(ʟPM)<0
Goto 5
// The unknown is still 1, so PRT is the product of the other two.
100I→N
PRT→D
If Z=1
Then
  PRT→N
  100→D
End
If D=0 and N=0
Goto 4
If D=0
Goto 3
N/D→X
If Z=1
Then
  X→I
  Disp "INTEREST=",X
End
If Z=2
Then
  X→P
  Disp "PRINCIPAL=",X
End
If Z=3
Disp "RATE % /YR=",X
If Z=4
Disp "YEARS=",X
Disp "TOTAL BALANCE=",P+I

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
Disp "USE 0 OR MORE"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("SIMPLE INTEREST","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
