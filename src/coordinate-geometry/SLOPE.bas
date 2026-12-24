// PrepMeCalc: Slope Calculator (prgmSLOPE)
// Slope of the line through (X1,Y1) and (X2,Y2).
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,C,D  the points (A,B) and (C,D)
// R,S  run and rise      K,J  see the comment below
// ʟPM is temporary and deleted at the end.

Lbl 1
ClrHome
Disp "SLOPE","(Y2-Y1)/(X2-X1)"
Input "X1=",A
Input "Y1=",B
Input "X2=",C
Input "Y2=",D
{A,B,C,D}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
C-A→R
D-B→S
ClrHome
If R=0
Goto 4
Disp "SLOPE=",S/R,"RISE=",S,"RUN=",R
If S=0
Disp "HORIZONTAL LINE"
If S=0
Goto 8

// Find the smallest K up to 100 that makes every number whole. J=1 if there is one.
0→K
Repeat J or K=100
  K+1→K
  max(abs(KʟPM-round(KʟPM,0))-1ᴇ⁻12abs(KʟPM))≤0 and max(abs(KʟPM))<1ᴇ5→J
End
If J=0
Goto 8
round(KʟPM,0)→ʟPM
ʟPM(3)-ʟPM(1)→R
ʟPM(4)-ʟPM(2)→S
// ►Frac works for denominators up to 9999.
If fPart(S/R)=0 or abs(R)/gcd(abs(R),abs(S))>9999
Goto 8
Pause
ClrHome
Disp "EXACT SLOPE=",S/R►Frac
Goto 8

Lbl 4
If S=0
Disp "SAME POINT TWICE","NO SINGLE LINE"
If S≠0
Disp "SLOPE UNDEFINED","VERTICAL LINE","X=",A
Goto 8

Lbl 6
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("SLOPE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
