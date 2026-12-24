// PrepMeCalc: Trig Graph Analyzer (prgmTRIGWAVE)
// Finds amplitude, period, phase shift, vertical shift, maximum and minimum of a sine, cosine or tangent graph.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,C,D  numbers in the equation, as entered
// F      1 sine or cosine, 0 tangent
// G      1 for A*F(BX+C)+D, 0 for A*F(B(X-C))+D
// W      half a turn in the unit of X: π or 180
// P,H    period and phase shift
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("TRIG GRAPHS","SINE OR COSINE",2,"TANGENT",3)
Lbl 2
1→F
Goto 4
Lbl 3
0→F
Lbl 4
Menu("EQUATION FORM","A*F(BX+C)+D",A,"A*F(B(X-C))+D",B)
Lbl A
1→G
Goto 5
Lbl B
0→G
Lbl 5
Menu("X IS IN","RADIANS",C,"DEGREES",D)
Lbl C
π→W
Goto E
Lbl D
180→W

Lbl E
ClrHome
If G
Disp "Y=A*F(BX+C)+D"
If not(G)
Disp "Y=A*F(B(X-C))+D"
Input "A=",A
Input "B=",B
Input "C=",C
Input "D=",D
{A,B,C,D}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If A=0 or B=0
Goto 7
If max(abs(ʟPM))≥1ᴇ30 or min(abs(A),abs(B))≤1ᴇ⁻30
Goto F

(1+F)W/abs(B)→P
C→H
If G
⁻C/B→H
ClrHome
If F
Disp "AMPLITUDE=",abs(A)
If not(F)
Disp "NO AMPLITUDE"
Disp "PERIOD=",P,"PHASE SHIFT=",H
If H>0
Disp "(RIGHT)"
If H<0
Disp "(LEFT)"
Pause
ClrHome
Disp "VERTICAL SHIFT=",D
If F
Disp "MAXIMUM=",D+abs(A),"MINIMUM=",D-abs(A)
If not(F)
Disp "ASYMPTOTE X=",H+P/2,"AND EVERY PERIOD","FROM THERE"
If A<0
Disp "A<0: FLIPPED"
If W=180
Goto 8
Pause
ClrHome
Disp "EXACT VALUES","PERIOD/π=",(1+F)/abs(B)►Frac
// Show the shift too if it is a simple fraction of π.
720H/π→T
If H≠0 and abs(T-round(T,0))≤1ᴇ⁻12abs(T)
Disp "PHASE SHIFT/π=",H/π►Frac
Goto 8

Lbl 6
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
ClrHome
Disp "A AND B CANNOT","BE 0: THE GRAPH","IS A FLAT LINE"
Goto 8
Lbl F
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("TRIG GRAPHS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
