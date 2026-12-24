// PrepMeCalc: Doubling & Half-Life (prgmHALFLIFE)
// Solves F=S*2^(T/H) or F=S*.5^(T/H), and turns a percent rate into H.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// B    factor per period: 2 for doubling, .5 for half-life
// Z    unknown: 1 final, 2 start, 3 time, 4 period, 5 period from a rate
// F,S  final and start amount    T  elapsed time
// H    doubling time or half-life
// R    percent rate              L  number of periods
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("DOUBLE/HALF","DOUBLING TIME",A,"HALF-LIFE",B,"MAIN MENU",9)
Lbl A
2→B
Goto G
Lbl B
.5→B
Lbl G
Menu("SOLVE FOR","FINAL AMOUNT",C,"START AMOUNT",D,"ELAPSED TIME",E,"DOUBLE/HALF",F,"PERIOD FROM %",H)
Lbl C
1→Z
Goto 2
Lbl D
2→Z
Goto 2
Lbl E
3→Z
Goto 2
Lbl F
4→Z
Goto 2
Lbl H
5→Z

Lbl 2
ClrHome
1→F
1→S
1→T
1→H
1→R
If B=2
Disp "DOUBLING TIME"
If B<2
Disp "HALF-LIFE"
If Z=5
Input "% PER PERIOD=",R
If Z=2 or Z=3 or Z=4
Input "FINAL=",F
If Z=1 or Z=3 or Z=4
Input "START=",S
If Z≠3 and Z≠5
Input "TIME=",T
If Z<4 and B=2
Input "DOUBLES IN=",H
If Z<4 and B<2
Input "HALF-LIFE=",H
ClrHome
{F,S,H,R,T}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, a product or quotient could overflow.
If max(abs(ʟPM))≥1ᴇ30 or min(abs(ʟPM)+(ʟPM=0))≤1ᴇ⁻30
Goto 7
If min({F,S,H,R})≤0 or T<0
Goto 5
If Z≥3
Goto I
T/H→L
If L≥190
Goto 7
If Z=1
Disp "FINAL AMOUNT=",SB^L
If Z=2
Disp "START AMOUNT=",F/B^L
Disp "PERIODS PASSED=",L
Goto 8

Lbl I
If Z=5
Goto J
ln(F/S)/ln(B)→L
If F-S=0
0→L
If L<0
Goto K
If Z=3
Disp "ELAPSED TIME=",LH,"PERIODS PASSED=",L
If Z=3
Goto 8
If L=0 and T=0
Goto 4
If L=0 or T=0
Goto 3
T/L→H
Goto M

// From a rate: B=(1±R/100)^H
Lbl J
If B<2
⁻R→R
1+R/100→G
If G≤0
Disp "DECAY RATE MUST","BE UNDER 100"
If G≤0
Goto 8
// A tinier rate would vanish in 1+R/100.
If abs(R)<1ᴇ⁻6
Goto 7
ln(B)/ln(G)→H
Lbl M
If B=2
Disp "DOUBLING TIME=",H
If B<2
Disp "HALF-LIFE=",H
Goto 8

Lbl K
Disp "NO SOLUTION"
If B=2
Disp "FINAL MUST BE","ABOVE START"
If B<2
Disp "FINAL MUST BE","BELOW START"
Goto 8
Lbl 4
Disp "INFINITELY MANY","SOLUTIONS"
Goto 8
Lbl 3
Disp "NO SOLUTION"
Goto 8
Lbl 5
Disp "MUST BE ABOVE 0","(TIME CAN BE 0)"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("DOUBLE/HALF","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
