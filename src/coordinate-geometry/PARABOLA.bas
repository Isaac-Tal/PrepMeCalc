// PrepMeCalc: Parabola Toolkit (prgmPARABOLA)
// Vertex, axis, focus, directrix and intercepts of a parabola that opens up or down.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// T  1 standard form, 2 vertex form, 3 vertex and a point
// A,B,C  Y=AX²+BX+C      H,K  vertex
// X,Y  known point, then the X-intercepts
// E  1/(4A), the distance from vertex to focus      F,D,W  scratch
// ʟPM is temporary and deleted at the end.

Lbl 1
ClrHome
Menu("PARABOLA","Y=AX²+BX+C",2,"Y=A(X-H)²+K",3,"VERTEX+POINT",4)
Lbl 2
ClrHome
1→T
Disp "Y=AX²+BX+C"
Input "A=",A
Input "B=",B
Input "C=",C
{A,B,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
If A=0
Goto A
⁻B/(2A)→H
B²-4AC→D
// Differences this small are only rounding error, here and below.
If abs(D)≤1ᴇ⁻12B²
0→D
⁻D/(4A)→K
Goto 5
Lbl 3
ClrHome
2→T
Disp "Y=A(X-H)²+K"
Input "A=",A
Input "H=",H
Input "K=",K
{A,H,K}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
If A=0
Goto A
Goto B
Lbl 4
ClrHome
3→T
Disp "VERTEX (H,K)","POINT (X,Y)"
Input "H=",H
Input "K=",K
Input "X=",X
Input "Y=",Y
{H,K,X,Y}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
If X=H or Y=K
Goto C
(Y-K)/(X-H)²→A
Lbl B
⁻2AH→B
AH²+K→C
If abs(C)≤1ᴇ⁻12abs(K)
0→C

Lbl 5
ClrHome
Disp "VERTEX X=",H,"VERTEX Y=",K,"AXIS X=",H
If A>0
Disp "OPENS UP"
If A<0
Disp "OPENS DOWN"
Pause
ClrHome
1/(4A)→E
K+E→F
If abs(F)≤1ᴇ⁻12abs(K)
0→F
K-E→D
If abs(D)≤1ᴇ⁻12abs(K)
0→D
Disp "FOCUS X=",H,"FOCUS Y=",F,"DIRECTRIX Y=",D
Pause
ClrHome
Disp "Y-INTERCEPT=",C
⁻K/A→W
If W<0
Disp "NO X-INTERCEPTS"
If W=0
Disp "X-INTERCEPT=",H
If W>0
Then
  // Adding numbers of the same sign avoids losing digits; C/A/X gives the other one.
  √(W)→X
  If H<0
  ⁻X→X
  H+X→X
  C/A/X→Y
  Disp "X-INTERCEPTS=",min(X,Y),max(X,Y)
End
Pause
ClrHome
If T=1
Disp "Y=A(X-H)²+K","A=",A,"H=",H,"K=",K
If T≠1
Disp "Y=AX²+BX+C","A=",A,"B=",B,"C=",C
Goto 8

Lbl A
ClrHome
Disp "NOT A PARABOLA","A CAN'T BE 0"
Goto 8
Lbl C
ClrHome
Disp "POINT CAN'T HAVE","THE SAME X OR Y","AS THE VERTEX"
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
Menu("PARABOLA","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
