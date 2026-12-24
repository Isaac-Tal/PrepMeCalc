// PrepMeCalc: Compound Interest (prgmCOMPINT)
// Solves A=P(1+R/(100N))^(NT) or A=P𝑒^(RT/100) for any one unknown.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z        unknown: 1 balance, 2 principal, 3 rate, 4 time
// N        compounding periods per year, or 0 for continuous
// A,P,R,T  balance, principal, rate in percent per year, years
// K        natural log of the growth in one year
// X        scratch, then the growth rate for one period
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("COMPOUND INT","PERIODIC",A,"CONTINUOUS",B,"MAIN MENU",9)
Lbl A
ClrHome
Disp "PERIODS PER YEAR","1=YEARLY","4=QUARTERLY","12=MONTHLY","365=DAILY"
Input "N=",N
ClrHome
If imag(N)≠0
Goto 6
If N≥1 and N≤366 and fPart(N)=0
Goto 2
Disp "N MUST BE WHOLE,","FROM 1 TO 366"
Goto 8
Lbl B
0→N
Lbl 2
Menu("SOLVE FOR","BALANCE",C,"PRINCIPAL",D,"RATE",E,"TIME",F)
Lbl C
1→Z
Goto G
Lbl D
2→Z
Goto G
Lbl E
3→Z
Goto G
Lbl F
4→Z

Lbl G
ClrHome
1→A
1→P
1→R
1→T
Disp "COMPOUND INT"
If Z≠1
Input "BALANCE=",A
If Z≠2
Input "PRINCIPAL=",P
If Z≠3
Input "RATE % /YR=",R
If Z≠4
Input "YEARS=",T
ClrHome
{A,P,R,T}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If min(A,P)≤0 or min(R,T)<0
Goto 5
If max(ʟPM)≥1ᴇ12 or min(ʟPM+(ʟPM=0))≤1ᴇ⁻6
Goto 7
If Z=3
Goto H

// ln(1+X) loses digits for a small X, so use its series there.
R/100→K
If N
Then
  K/N→X
  ln(1+X)→K
  If X<.001
  X-X²/2+X³/3-X^4/4→K
  NK→K
End
Goto I

// Rate: T must not be 0.
Lbl H
If A-P<0
Goto J
If T=0 and A-P=0
Goto 4
If T=0
Goto 3
ln(A/P)/T→K

Lbl I
If Z=4
Goto K
If max(K,KT)≥130
Goto 7
If Z=1
Then
  P𝑒^(KT)→A
  Disp "BALANCE=",A
End
If Z=2
Then
  A𝑒^(⁻KT)→P
  Disp "PRINCIPAL=",P
End
If Z=3
Then
  // 𝑒^(X)-1 also loses digits for a small X.
  100K→R
  If N
  Then
    K/N→X
    𝑒^(X)-1→R
    If X<.001
    X+X²/2+X³/6+X^4/24→R
    100NR→R
  End
  Disp "RATE % /YR=",R
End
Goto L

Lbl K
If A-P<0
Goto J
If K=0 and A-P=0
Goto 4
If K=0
Goto 3
If K≥130
Goto 7
Disp "YEARS=",ln(A/P)/K
Lbl L
Disp "INTEREST=",A-P,"YEARLY YIELD %=",100(𝑒^(K)-1)
Goto 8

Lbl J
Disp "BALANCE IS BELOW","THE PRINCIPAL"
Goto 8
Lbl 4
Disp "INFINITELY MANY","SOLUTIONS"
Goto 8
Lbl 3
Disp "NO SOLUTION"
Goto 8
Lbl 5
Disp "MONEY MUST BE","ABOVE 0. RATE","AND TIME MUST BE","0 OR MORE"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("COMPOUND INT","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
