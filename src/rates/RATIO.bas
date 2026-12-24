// PrepMeCalc: Ratio Solver (prgmRATIO)
// Simplifies a ratio, solves A:B=C:X, and splits a total by a ratio.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z      1 simplify, 2 equivalent ratio, 3 split a total
// A,B,C  terms entered     T  total      P  part just entered
// N      number of parts, S their sum, ʟPM the parts (Z=3)
// K      1 while showing exact shares
// E      input problem: 1 not real, 2 too large, 3 negative
// X=N/D  the answer        G  common factor
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("RATIOS","SIMPLIFY A:B",A,"SOLVE A:B=C:X",B,"SPLIT A TOTAL",C,"MAIN MENU",9)
Lbl A
1→Z
Goto 2
Lbl B
2→Z

Lbl 2
ClrHome
1→C
If Z=1
Disp "SIMPLIFY A:B"
If Z=2
Disp "A:B=C:X"
Input "A=",A
Input "B=",B
If Z=2
Input "C=",C
ClrHome
{A,B,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, a product or quotient could overflow.
If max(abs(ʟPM))≥1ᴇ30 or min(abs(ʟPM)+(ʟPM=0))≤1ᴇ⁻30
Goto 7
If min(ʟPM)≤0
Goto 5
If Z=2
Goto D
// Up to 3 decimal places can be scaled to whole numbers.
1000{A,B}→ʟPM
If max(fPart(ʟPM))>0 or max(ʟPM)≥1ᴇ12
Then
  Disp "CANNOT WRITE IN","WHOLE NUMBERS"
Else
  gcd(1000A,1000B)→G
  Disp "SIMPLEST A=",1000A/G,"SIMPLEST B=",1000B/G
End
Disp "A/B=",A/B
Goto 8

Lbl D
BC→N
A→D
N/D→X
Disp "X=",X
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

Lbl C
ClrHome
Disp "SPLIT A TOTAL"
Input "TOTAL=",T
ClrHome
If imag(T)≠0
Goto 6
If T≤0
Goto 5
If T≥1ᴇ30 or T≤1ᴇ⁻30
Goto 7
DelVar ʟPM
9→dim(ʟPM)
0→N
0→E
Repeat P=0 or E or N=9
  ClrHome
  Disp "RATIO PART",N+1,"0 TO FINISH"
  Input "PART=",P
  imag(P)≠0→E
  real(P)→P
  If P<0
  3→E
  If abs(P)≥1ᴇ30 or abs(P)≤1ᴇ⁻30 and P≠0
  2→E
  If P≠0 and E=0
  Then
    N+1→N
    P→ʟPM(N)
  End
End
ClrHome
If E=1
Goto 6
If E=2
Goto 7
If E=3
Goto 5
If N<2
Disp "ENTER 2 TO 9","PARTS"
If N<2
Goto 8
sum(ʟPM)→S
0→K
Lbl 3
For(I,1,N)
  Disp "SHARE "+sub("123456789",I,1)+"="
  If K=0
  Disp TʟPM(I)/S
  If K
  Disp TʟPM(I)/S►Frac
  If fPart(I/3)=0 and I<N
  Then
    Pause
    ClrHome
  End
End
// Exact shares: only for whole numbers, when some decimal does not end.
If K or T≥1ᴇ5 or S≥1ᴇ4
Goto 8
If fPart(T)>0 or max(fPart(ʟPM))>0
Goto 8
If max(fPart(1ᴇ6*TʟPM/S))=0
Goto 8
1→K
Pause
ClrHome
Disp "EXACT SHARES"
Goto 3

Lbl 5
Disp "MUST BE ABOVE 0"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("RATIOS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
