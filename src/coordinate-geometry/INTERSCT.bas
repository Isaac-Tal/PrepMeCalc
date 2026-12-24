// PrepMeCalc: Intersection Finder (prgmINTERSCT)
// Point where two lines meet, or whether they are parallel or the same line.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// P,Q,R  first line as PX+QY=R      S,T,U  second line
// W  determinant PT-QS
// E,F  the point is (E/W,F/W)
// K,J  see the comment below
// ʟPM is temporary and deleted at the end.

Lbl 1
ClrHome
Menu("INTERSECTION","Y=MX+B",2,"AX+BY=C",3)
Lbl 2
ClrHome
Disp "Y=M1X+B1","Y=M2X+B2"
Input "M1=",P
Input "B1=",R
Input "M2=",S
Input "B2=",U
⁻1→Q
⁻1→T
⁻R→R
⁻U→U
Goto 4
Lbl 3
ClrHome
Disp "LINE 1: AX+BY=C"
Input "A=",P
Input "B=",Q
Input "C=",R
ClrHome
Disp "LINE 2: AX+BY=C"
Input "A=",S
Input "B=",T
Input "C=",U

Lbl 4
{P,Q,R,S,T,U}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
If (P=0 and Q=0) or (S=0 and T=0)
Goto 5
// Find the smallest K up to 100 that makes every number whole. J=1 if there is one.
0→K
Repeat J or K=100
  K+1→K
  max(abs(KʟPM-round(KʟPM,0))-1ᴇ⁻12abs(KʟPM))≤0 and max(abs(KʟPM))<1ᴇ5→J
End
// Whole numbers describe the same lines and make the arithmetic exact.
If J
round(KʟPM,0)→ʟPM
ʟPM(1)→P
ʟPM(2)→Q
ʟPM(3)→R
ʟPM(4)→S
ʟPM(5)→T
ʟPM(6)→U
PT-QS→W
RT-QU→E
PU-RS→F
// Differences this small are only rounding error.
If abs(W)≤1ᴇ⁻12(abs(PT)+abs(QS))
0→W
If abs(E)≤1ᴇ⁻12(abs(RT)+abs(QU))
0→E
If abs(F)≤1ᴇ⁻12(abs(PU)+abs(RS))
0→F
ClrHome
If W=0
Goto A
Disp "LINES MEET AT","X=",E/W,"Y=",F/W
If abs(PS+QT)≤1ᴇ⁻12(abs(PS)+abs(QT))
Disp "PERPENDICULAR"
If J=0
Goto 8
If fPart(E/W)=0 and fPart(F/W)=0
Goto 8
// ►Frac works for denominators up to 9999.
abs(W)→W
If gcd(W,abs(E)+W(E=0))<W/9999 or gcd(W,abs(F)+W(F=0))<W/9999
Goto 8
If max(abs(E),abs(F))/W>1ᴇ5
Goto 8
Pause
ClrHome
PT-QS→W
Disp "EXACT POINT","X=",E/W►Frac
Disp "Y=",F/W►Frac
Goto 8

Lbl A
If E=0 and F=0
Disp "INFINITELY MANY","SOLUTIONS","SAME LINE"
If E≠0 or F≠0
Disp "NO SOLUTION","PARALLEL LINES"
Goto 8
Lbl 5
ClrHome
Disp "NOT A LINE","A AND B ARE 0"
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
Menu("INTERSECTION","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
