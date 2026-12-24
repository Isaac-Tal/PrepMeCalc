// PrepMeCalc: Margin of Error (prgmMARGERR)
// Margin of error and confidence interval for a proportion, the sample size for a wanted
// margin, and the margin behind a given interval.
// Uses the normal approximation P±Z√(P(1-P)/N). It assumes a random sample, and it is
// unreliable with fewer than 10 people on either side; the program warns about that.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// J      1 if the result is entered as a count, 0 if as a percent
// N      sample size               X     count
// P      sample proportion, 0 to 1
// C      confidence in percent     Z     its critical value
// E      margin of error (0 to 1, or percent in the last tool)
// L,H    interval ends in percent
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("MARGIN OF ERROR","FROM A COUNT",2,"FROM A PERCENT",3,"SAMPLE SIZE",4,"FROM INTERVAL",5,"MAIN MENU",9,"QUIT",0)
Lbl 2
1→J
Goto 6
Lbl 3
0→J
Lbl 6
0→X
0→P
ClrHome
Input "SAMPLE SIZE=",N
If J
Input "COUNT=",X
If J=0
Input "PERCENT=",P
Input "CONFIDENCE %=",C
{N,X,P,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If N<1 or N≥1ᴇ10 or fPart(N)≠0
Goto A
If J and (X<0 or X>N or fPart(X)≠0)
Goto B
If P<0 or P>100
Goto D
If C<1 or C>99.9999
Goto E
P/100→P
If J
X/N→P
invNorm(.5+C/200)→Z
Z√(P(1-P)/N)→E
ClrHome
Disp "SAMPLE %=",100P,"MARGIN (+/-%)=",100E
Pause
ClrHome
Disp "INTERVAL IN %","LOW=",100max(0,P-E),"HIGH=",100min(1,P+E)
Pause
ClrHome
Disp "ASSUMES A RANDOM","SAMPLE"
If N*min(P,1-P)<10
Disp "WARNING: UNDER","10 YES OR 10 NO.","NOT RELIABLE"
Goto 8

Lbl 4
ClrHome
Input "MARGIN (+/-%)=",E
Input "CONFIDENCE %=",C
Disp "EXPECTED %","(50 IF UNKNOWN)"
Input "PERCENT=",P
{E,C,P}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If E<.001 or E≥100
Goto F
If C<1 or C>99.9999
Goto E
If P≤0 or P≥100
Goto D
invNorm(.5+C/200)→Z
// Round up, but not because of an error in the last digits.
⁻int(⁻round(P(100-P)(Z/E)²,6))→N
ClrHome
Disp "SAMPLE SIZE=",N,"ASSUMES A RANDOM","SAMPLE"
Goto 8

Lbl 5
ClrHome
Disp "INTERVAL IN %"
Input "LOW=",L
Input "HIGH=",H
{L,H}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If min(ʟPM)<0 or max(ʟPM)>100
Goto D
If L>H
Goto G
ClrHome
Disp "SAMPLE %=",(L+H)/2,"MARGIN (+/-%)=",(H-L)/2
Goto 8

Lbl A
ClrHome
Disp "SAMPLE SIZE MUST","BE A WHOLE","NUMBER FROM 1 UP"
Goto 8
Lbl B
ClrHome
Disp "COUNT MUST BE","WHOLE, FROM 0 TO","SAMPLE SIZE"
Goto 8
Lbl D
ClrHome
Disp "PERCENT MUST BE","BETWEEN 0 AND","100"
Goto 8
Lbl E
ClrHome
Disp "CONFIDENCE MUST","BE FROM 1 TO","99.9999"
Goto 8
Lbl F
ClrHome
Disp "MARGIN MUST BE","AT LEAST .001","AND UNDER 100"
Goto 8
Lbl G
ClrHome
Disp "LOW MUST NOT BE","ABOVE HIGH"
Goto 8
Lbl 7
ClrHome
Disp "USE REAL NUMBERS"

Lbl 8
Pause
DelVar ʟPM
Menu("MARGIN OF ERROR","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
