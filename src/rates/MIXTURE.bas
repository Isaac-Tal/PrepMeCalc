// PrepMeCalc: Mixture Solver (prgmMIXTURE)
// Mixes amounts by percent strength or by price, and finds amounts for a target.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z      1 combine, 2 add to reach a target, 3 split a total
// M      largest value allowed: 100 for percents
// A,P    amount and value of part 1      Q  value of part 2
// T      target value
// S,W    sums of the amounts and of amount times value
// E      input problem: 1 not real, 2 too large, 3 out of range
// X=N/D  the answer        G  common factor for the exact form
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("MIXTURES","PERCENT MIX",A,"PRICE MIX",B,"MAIN MENU",9)
Lbl A
100→M
Goto F
Lbl B
1ᴇ20→M
Lbl F
Menu("SOLVE FOR","FINAL MIX",C,"ADD TO REACH",D,"SPLIT A TOTAL",E)
Lbl C
1→Z
Goto G
Lbl D
2→Z
Goto G
Lbl E
3→Z

Lbl G
If Z=1
Goto H
ClrHome
If Z=2
Disp "HOW MUCH TO ADD"
If Z=3
Disp "SPLIT A TOTAL"
If M=100
Disp "VALUE = PERCENT"
If M>100
Disp "VALUE = PRICE"
If Z=2
Input "AMOUNT 1=",A
If Z=3
Input "TOTAL AMOUNT=",A
Input "VALUE 1=",P
Input "VALUE 2=",Q
Input "TARGET VALUE=",T
ClrHome
{A,P,Q,T}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, a product or quotient could overflow.
If max(abs(ʟPM))≥1ᴇ20 or min(abs(ʟPM)+(ʟPM=0))≤1ᴇ⁻20
Goto 7
If A≤0 or min(ʟPM)<0 or max({P,Q,T})>M
Goto 5
// Z=2: X=A(T-P)/(Q-T).  Z=3: X=A(T-Q)/(P-Q) is the amount of part 1.
A(T-P)→N
Q-T→D
If Z=3
Then
  A(T-Q)→N
  P-Q→D
End
If D=0 and N=0
Goto 4
If D=0
Goto 3
N/D→X
If X<0 or Z=3 and X>A
Goto 3
If Z=2
Disp "ADD OF VALUE 2=",X,"NEW TOTAL=",A+X
If Z=3
Disp "AMOUNT 1=",X,"AMOUNT 2=",A-X
Goto J

Lbl H
0→S
0→W
0→E
0→I
Repeat A=0 or E
  ClrHome
  Disp "PART",I+1,"AMOUNT 0 = DONE"
  Input "AMOUNT=",A
  0→P
  If A≠0
  Then
    If M=100
    Input "PERCENT=",P
    If M>100
    Input "PRICE=",P
  End
  max(imag(A)≠0,imag(P)≠0)→E
  real(A)→A
  real(P)→P
  If min(A,P)<0 or P>M
  3→E
  If max(A,P)≥1ᴇ20
  2→E
  If E=0
  Then
    I+(A≠0)→I
    S+A→S
    W+AP→W
  End
End
ClrHome
If E=1
Goto 6
If E=2
Goto 7
If E=3
Goto 5
If S=0
Disp "ENTER AT LEAST","ONE AMOUNT"
If S=0
Goto 8
If S≤1ᴇ⁻20
Goto 7
W→N
S→D
W/S→X
If M=100
Disp "MIX PERCENT=",X,"TOTAL AMOUNT=",S,"PURE AMOUNT=",W/100
If M>100
Disp "PRICE PER UNIT=",X,"TOTAL AMOUNT=",S,"TOTAL COST=",W

Lbl J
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
Disp "NO SOLUTION","THE TARGET MUST","BE BETWEEN THE","TWO VALUES"
Goto 8
Lbl 5
Disp "AMOUNTS MUST BE","ABOVE 0, VALUES","0 OR MORE, AND","PERCENTS TO 100"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("MIXTURES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
