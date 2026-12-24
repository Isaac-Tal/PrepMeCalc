// PrepMeCalc: Coordinate Area (prgmCOORAREA)
// Area and perimeter of a polygon from its corners, with the shoelace formula.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N  number of corners
// ʟPMX, ʟPMY  corners, measured from the first one; the first is repeated at the end
// S,T  twice the signed area, and the size of its terms      P  perimeter
// A,B,C,D  directions of two sides      F  1 if two sides cross
// I,J  counters      X,Y,E,G  scratch
// ʟPM, ʟPMX and ʟPMY are temporary and deleted at the end.

Lbl 1
ClrHome
Disp "POLYGON AREA","GO AROUND THE","SHAPE IN ORDER"
Input "CORNERS(3-12)=",N
If imag(N)≠0
Goto 6
If N<3 or N>12 or fPart(N)≠0
Goto 4
N→dim(ʟPMX)
N→dim(ʟPMY)
For(I,1,N)
  ClrHome
  Disp "CORNER",I
  Input "X=",X
  Input "Y=",Y
  X→ʟPMX(I)
  Y→ʟPMY(I)
End
augment(ʟPMX,ʟPMY)→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
// Measuring from the first corner keeps the numbers small.
ʟPMX-ʟPMX(1)→ʟPMX
ʟPMY-ʟPMY(1)→ʟPMY
0→ʟPMX(N+1)
0→ʟPMY(N+1)

0→S
0→T
0→P
For(I,1,N)
  ʟPMX(I)ʟPMY(I+1)→X
  ʟPMX(I+1)ʟPMY(I)→Y
  S+X-Y→S
  T+abs(X)+abs(Y)→T
  P+√((ʟPMX(I+1)-ʟPMX(I))²+(ʟPMY(I+1)-ʟPMY(I))²)→P
End

// The formula is wrong if two sides cross, so look at every pair that shares no corner.
0→F
For(I,1,N-2)
  ʟPMX(I+1)-ʟPMX(I)→A
  ʟPMY(I+1)-ʟPMY(I)→B
  For(J,I+2,N-(I=1))
    ʟPMX(J)-ʟPMX(I)→X
    ʟPMY(J)-ʟPMY(I)→Y
    ʟPMX(J+1)-ʟPMX(I)→E
    ʟPMY(J+1)-ʟPMY(I)→G
    E-X→C
    G-Y→D
    // They cross if each side has the other's ends on opposite sides.
    If (AY-BX)(AG-BE)<0 and (CY-DX)(C(Y-B)-D(X-A))<0
    1→F
  End
End
ClrHome
If F
Goto 5
// An area this small is only rounding error.
If abs(S)≤1ᴇ⁻12T
Goto 3
Disp "AREA=",abs(S)/2,"PERIMETER=",P
Goto 8

Lbl 3
Disp "AREA IS 0","CORNERS ARE ON A","LINE OR REPEAT"
Goto 8
Lbl 4
ClrHome
Disp "ENTER A WHOLE","NUMBER FROM 3","TO 12"
Goto 8
Lbl 5
Disp "SIDES CROSS","ENTER CORNERS IN","ORDER AROUND"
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
DelVar ʟPMX
DelVar ʟPMY
Menu("POLYGON AREA","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
