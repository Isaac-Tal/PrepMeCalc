// PrepMeCalc: Distance, Rate & Time (prgmDISTRATE)
// Solves D=RT for any variable, and finds the average speed of a two-part trip.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z      unknown: 1 distance, 2 rate, 3 time, 4 average speed
// A,R,T  distance, rate, time (Z=4: A,R for part 1 and B,S for part 2)
// X=N/D  the answer        G  common factor for the exact form
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("DIST/RATE/TIME","DISTANCE",A,"RATE",B,"TIME",C,"AVERAGE SPEED",D,"MAIN MENU",9)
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
1→A
1→B
1→R
1→S
1→T
Disp "DISTANCE=RATE*T","MATCH THE UNITS"
If Z=2 or Z=3
Input "DISTANCE=",A
If Z=1 or Z=3
Input "RATE=",R
If Z<3
Input "TIME=",T
If Z<4
Goto E
ClrHome
Disp "TWO-PART TRIP"
Input "DISTANCE 1=",A
Input "RATE 1=",R
Input "DISTANCE 2=",B
Input "RATE 2=",S
Lbl E
ClrHome
{A,B,R,S,T}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, a product or quotient could overflow.
If max(abs(ʟPM))≥1ᴇ20 or min(abs(ʟPM)+(ʟPM=0))≤1ᴇ⁻20
Goto 7
If min(ʟPM)<0
Goto 5
If Z=4 and min(R,S)=0
Goto 5
If Z=4 and A+B=0
Goto 5

A→N
If Z=1
RT→N
1→D
If Z=2
T→D
If Z=3
R→D
If Z=4
Then
  (A+B)RS→N
  AS+BR→D
End
If D=0 and N=0
Goto 4
If D=0
Goto 3
N/D→X
If Z=1
Disp "DISTANCE=",X
If Z=2
Disp "RATE=",X
If Z=3
Disp "TIME=",X
If Z=4
Disp "AVERAGE SPEED=",X,"TOTAL DISTANCE=",A+B,"TOTAL TIME=",(A+B)/X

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
Disp "USE 0 OR MORE.","A TRIP NEEDS A","RATE ABOVE 0 AND","SOME DISTANCE"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("DIST/RATE/TIME","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
