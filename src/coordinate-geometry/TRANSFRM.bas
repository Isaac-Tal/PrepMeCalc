// PrepMeCalc: Transformation Toolkit (prgmTRANSFRM)
// Translates, reflects, rotates or dilates points. Keep choosing NEXT POINT to move a whole figure.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Every move is (X,Y) to (PX+QY+E,RX+SY+F).
// Z    1 translate, 2 reflect over Y=GX+K, 3 reflect over X=H, 4 rotate, 5 dilate
// G    slope, angle or scale factor      H,K  shift, line or center
// X,Y  point      C,D  its image
// ʟPM is temporary and deleted at the end.

Lbl 1
ClrHome
0→G
0→H
0→K
Menu("TRANSFORMS","TRANSLATE",2,"REFLECT",3,"ROTATE",4,"DILATE",5)
Lbl 2
1→Z
ClrHome
Disp "TRANSLATE","LEFT/DOWN IS ⁻"
Input "MOVE X BY ",H
Input "MOVE Y BY ",K
Goto B
Lbl 3
2→Z
Menu("REFLECT OVER","X-AXIS",B,"Y-AXIS",3A,"LINE Y=X",3B,"LINE Y=⁻X",3C,"LINE X=A",3D,"LINE Y=B",3E,"LINE Y=MX+B",3F)
Lbl 3A
3→Z
Goto B
Lbl 3B
1→G
Goto B
Lbl 3C
⁻1→G
Goto B
Lbl 3D
3→Z
ClrHome
Disp "OVER LINE X=A"
Input "A=",H
Goto B
Lbl 3E
ClrHome
Disp "OVER LINE Y=B"
Input "B=",K
Goto B
Lbl 3F
ClrHome
Disp "OVER Y=MX+B"
Input "M=",G
Input "B=",K
Goto B
Lbl 4
4→Z
Menu("ROTATE","90 CCW",4A,"180",4B,"90 CW",4C,"OTHER ANGLE",4D)
Lbl 4A
90→G
Goto A
Lbl 4B
180→G
Goto A
Lbl 4C
⁻90→G
Goto A
Lbl 4D
ClrHome
Disp "COUNTERCLOCKWISE","IS +, CW IS ⁻"
Input "DEGREES=",G
Goto A
Lbl 5
5→Z
ClrHome
Disp "DILATE"
Input "SCALE FACTOR=",G
Lbl A
ClrHome
Disp "CENTER","(0,0) IS ORIGIN"
Input "CENTER X=",H
Input "CENTER Y=",K

Lbl B
{G,H,K}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
If Z=5 and G=0
Goto C
1→P
0→Q
0→R
1→S
H→E
K→F
If Z=2
Then
  1+G²→W
  (1-G²)/W→P
  2G/W→Q
  Q→R
  ⁻P→S
  ⁻QK→E
  2K/W→F
End
If Z=3
Then
  ⁻1→P
  2H→E
End
If Z=4
Then
  If abs(G)≥360
  360fPart(G/360)→G
  cos(G°)→P
  sin(G°)→R
  // Quarter turns must give exact zeros.
  If abs(P)<1ᴇ⁻12
  0→P
  If abs(R)<1ᴇ⁻12
  0→R
  ⁻R→Q
  P→S
End
If Z=5
Then
  G→P
  G→S
End
If Z≥4
Then
  H-PH-QK→E
  K-RH-SK→F
End

Lbl D
ClrHome
Disp "POINT (X,Y)"
Input "X=",X
Input "Y=",Y
{X,Y}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
PX+QY+E→C
RX+SY+F→D
// Results this small are only rounding error.
If abs(C)≤1ᴇ⁻12(abs(PX)+abs(QY)+abs(E))
0→C
If abs(D)≤1ᴇ⁻12(abs(RX)+abs(SY)+abs(F))
0→D
Disp "NEW X=",C,"NEW Y=",D
Pause
DelVar ʟPM
Menu("TRANSFORMS","NEXT POINT",D,"AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl C
ClrHome
Disp "SCALE FACTOR","CAN'T BE 0"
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
Menu("TRANSFORMS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
