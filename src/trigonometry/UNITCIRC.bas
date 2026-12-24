// PrepMeCalc: Unit Circle Calculator (prgmUNITCIRC)
// Shows the coterminal and reference angles, quadrant, coordinates and tangent, with exact values for special angles.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// X      angle as entered
// D      coterminal angle, 0 up to 360 degrees      R  reference angle in degrees
// W      changes degrees to the unit the user picked
// J      1 if D is a multiple of 15 degrees
// S,C    sine and cosine (Y and X on the circle)
// M,T    4S² as a whole number, and rounding helper
// Str6 and Str7 are temporary and deleted at the end.

Lbl 1
Menu("UNIT CIRCLE","DEGREES",2,"RADIANS",3)
Lbl 2
ClrHome
Disp "UNIT CIRCLE"
Input "DEGREES=",X
If imag(X)≠0
Goto 6
If abs(X)≥1ᴇ5
Goto 7
1→W
X→D
fPart(X/15)=0→J
sin(X°)→S
cos(X°)→C
Goto 4

Lbl 3
ClrHome
Disp "UNIT CIRCLE"
Input "RADIANS=",X
If imag(X)≠0
Goto 6
If abs(X)≥1ᴇ5
Goto 7
π/180→W
sin(Xʳ)→S
cos(Xʳ)→C
// Typing π/6 gives a rounded number. Recognize it as 30 degrees.
180X/π→D
15round(D/15,0)→T
abs(D-T)≤1ᴇ⁻12abs(D)→J
If J
T→D

Lbl 4
D-360int(D/360)→D
If J
Then
  sin(D°)→S
  cos(D°)→C
  // At a multiple of 15 degrees, a tiny result is only rounding error.
  If abs(S)<1ᴇ⁻9
  0→S
  If abs(C)<1ᴇ⁻9
  0→C
End
min({D,abs(180-D),360-D})→R
ClrHome
Disp "COTERMINAL=",DW,"REFERENCE=",RW
If fPart(D/90)=0
Disp "ON AN AXIS"
If fPart(D/90)≠0
Disp "QUADRANT=",1+int(D/90)
Pause
ClrHome
Disp "X=COS=",C,"Y=SIN=",S
If C=0
Disp "TAN=","UNDEFINED"
If C≠0
Disp "TAN=",S/C

// 4S² is a whole number at multiples of 30 and 45 degrees, but not at 15 or 75.
round(4S²,0)→M
If J=0 or abs(4S²-M)>1ᴇ⁻9
Goto 8
Pause
ClrHome
// Each value takes 5 characters. √( counts as one.
"0    1/2  √(2)/2√(3)/21    "→Str6
"0    √(3)/31    √(3)  UNDEF"→Str7
Disp "EXACT VALUES","MULTIPLE OF π=",D/180►Frac
Disp "X=COS="+sub(" ⁻",1+(C<0),1)+sub(Str6,21-5M,5)
Disp "Y=SIN="+sub(" ⁻",1+(S<0),1)+sub(Str6,5M+1,5)
Disp "TAN="+sub(" ⁻",1+(SC<0),1)+sub(Str7,5M+1,5)
Goto 8

Lbl 6
ClrHome
Disp "USE A REAL","NUMBER"
Goto 8
Lbl 7
ClrHome
Disp "ANGLE MUST BE","UNDER 100000"

Lbl 8
Pause
DelVar Str6
DelVar Str7
Menu("UNIT CIRCLE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
