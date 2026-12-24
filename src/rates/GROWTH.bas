// PrepMeCalc: Exponential Growth & Decay (prgmGROWTH)
// Solves F=S(1+R/100)^T for the final value, start value, rate or time.
// R is the percent change per time period. A negative R means decay.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z    unknown: 1 final, 2 start, 3 rate, 4 time
// F,S  final and start value    R  rate in percent
// T    time in periods          G  factor per period
// X    the answer               U  size check
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("GROWTH/DECAY","FINAL VALUE",A,"START VALUE",B,"RATE",C,"TIME",D,"MAIN MENU",9)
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
1→F
1→S
1→R
1→T
Disp "F=S(1+R/100)^T","DECAY: USE ⁻ R"
If Z≠1
Input "FINAL F=",F
If Z≠2
Input "START S=",S
If Z≠3
Input "RATE % R=",R
If Z≠4
Input "TIME T=",T
ClrHome
{F,S,R,T}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, a product or quotient could overflow.
If max(abs(ʟPM))≥1ᴇ30 or min(abs(ʟPM)+(ʟPM=0))≤1ᴇ⁻30
Goto 7
1+R/100→G
If G≤0
Goto 5
If Z≥3
Goto E
If abs(Tlog(G))≥60
Goto 7
If Z=1
Then
  SG^T→X
  Disp "FINAL VALUE=",X
Else
  F/G^T→X
  Disp "START VALUE=",X
End
Disp "GROWTH FACTOR=",G
Goto 8

// Rate or time: F/S must be positive, and T or the growth must not be 0.
Lbl E
If F=0 and S=0
Goto 4
If FS≤0
Goto 3
T→U
If Z=4
G-1→U
If U=0 and F-S=0
Goto 4
If U=0
Goto 3
If Z=4
Goto F
log(F/S)/T→U
If abs(U)≥60
Goto 7
(F/S)^(1/T)→G
100(G-1)→X
If X>0
Disp "GROWTH"
If X<0
Disp "DECAY"
Disp "RATE %=",X,"GROWTH FACTOR=",G
Goto 8
Lbl F
ln(F/S)/ln(G)→X
Disp "TIME=",X
If X<0
Disp "NEGATIVE MEANS","BEFORE THE START"
Goto 8

Lbl 4
Disp "INFINITELY MANY","SOLUTIONS"
Goto 8
Lbl 3
Disp "NO SOLUTION"
Goto 8
Lbl 5
Disp "RATE MUST BE","ABOVE ⁻100%"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("GROWTH/DECAY","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
