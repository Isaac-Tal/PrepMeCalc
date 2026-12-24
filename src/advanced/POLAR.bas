// PrepMeCalc: Polar Coordinates (prgmPOLAR)
// Converts between rectangular (X,Y) and polar (R, ANGLE), in degrees or radians.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// X,Y  rectangular point     R  distance from the origin
// A    angle as typed        U  1 if A is in degrees, 0 if radians
// M    larger of abs(X), abs(Y)    T  angle as a fraction of π, 0 up to 2

Lbl 1
Menu("POLAR COORDS","RECT TO POLAR",A,"POLAR, DEGREES",B,"POLAR, RADIANS",C,"MAIN MENU",9,"QUIT",0)
Lbl A
ClrHome
Disp "(X,Y) TO POLAR"
Input "X=",X
Input "Y=",Y
If imag(X)≠0 or imag(Y)≠0
Goto 6
max(abs(X),abs(Y))→M
If M≥1ᴇ99
Goto 7
ClrHome
If M=0
Disp "R=",0,"THE ORIGIN:","ANY ANGLE WORKS"
If M=0
Goto 8
// Dividing by M first keeps the squares from overflowing.
M√((X/M)²+(Y/M)²)→R
// Dividing by the right angle sin⁻¹(1) makes this independent of the angle mode.
R►Pθ(X/M,Y/M)/(2sin⁻¹(1))→T
If T<0
T+2→T
Disp "R=",R,"DEGREES=",180T,"RADIANS=",πT
Pause
If M≥1ᴇ5
Goto 2
If fPart(R)=0 and abs(12T-round(12T,0))>1ᴇ⁻10
Goto 2
ClrHome
Disp "EXACT FORM"
If fPart(R)≠0
Disp "R²=",X²+Y²►Frac
If abs(12T-round(12T,0))≤1ᴇ⁻10
Disp "ANGLE/π=",round(12T,0)/12►Frac
Pause
Lbl 2
ClrHome
Disp "SAME POINT","R=",⁻R,"DEGREES=",180T+180-360(T≥1)
Goto 8

Lbl B
1→U
Goto 3
Lbl C
0→U
Lbl 3
ClrHome
Disp "POLAR TO (X,Y)"
Input "R=",R
If U=1
Input "DEGREES=",A
If U=0
Input "RADIANS=",A
If imag(R)≠0 or imag(A)≠0
Goto 6
If abs(R)≥1ᴇ99 or abs(A)≥1ᴇ6
Goto 7
If U=1
Then
  cos(A°)→X
  sin(A°)→Y
Else
  cos(Aʳ)→X
  sin(Aʳ)→Y
End
// A sine or cosine this small is rounding error.
If abs(X)<1ᴇ⁻11
0→X
If abs(Y)<1ᴇ⁻11 and abs(A)≥.1
0→Y
ClrHome
Disp "X=",RX,"Y=",RY
Goto 8

Lbl 6
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
ClrHome
Disp "NUMBER TOO LARGE"

Lbl 8
Pause
Menu("POLAR COORDS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
