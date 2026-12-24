// PrepMeCalc: Trigonometry Toolkit (prgmTRIGFUNC)
// Shows sin, cos, tan, csc, sec and cot of an angle in degrees or radians, with exact values for special angles.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// X      angle as entered         D  the same angle in degrees
// J      1 if D is a multiple of 15 degrees
// S,C    sine and cosine
// M,N    4S² and 4C², which are 0 to 4 at the special angles
// Str6 to Str8 hold the exact values for M or N from 0 to 4. They are deleted at the end.

Lbl 1
Menu("TRIG FUNCTIONS","DEGREES",2,"RADIANS",3)
Lbl 2
ClrHome
Disp "SIX TRIG FUNCS"
Input "DEGREES=",X
If imag(X)≠0
Goto 6
If abs(X)≥1ᴇ5
Goto 7
X-360int(X/360)→D
fPart(D/15)=0→J
sin(D°)→S
cos(D°)→C
Goto 4

Lbl 3
ClrHome
Disp "SIX TRIG FUNCS"
Input "RADIANS=",X
If imag(X)≠0
Goto 6
If abs(X)≥1ᴇ5
Goto 7
sin(Xʳ)→S
cos(Xʳ)→C
// Typing π/6 gives a rounded number. Recognize it as 30 degrees.
180X/π→D
15round(D/15,0)→T
abs(D-T)≤1ᴇ⁻12abs(D)→J
If J
Then
  sin(T°)→S
  cos(T°)→C
End

Lbl 4
// At a multiple of 15 degrees, a tiny result is only rounding error.
If J and abs(S)<1ᴇ⁻9
0→S
If J and abs(C)<1ᴇ⁻9
0→C
ClrHome
Disp "SIN=",S,"COS=",C
If C=0
Disp "TAN=","UNDEFINED"
If C≠0
Disp "TAN=",S/C
Pause
ClrHome
If S=0
Disp "CSC=","UNDEFINED"
If S≠0
Disp "CSC=",1/S
If C=0
Disp "SEC=","UNDEFINED"
If C≠0
Disp "SEC=",1/C
If S=0
Disp "COT=","UNDEFINED"
If S≠0
Disp "COT=",C/S

// 4S² is a whole number at multiples of 30 and 45 degrees, but not at 15 or 75.
round(4S²,0)→M
4-M→N
If J=0 or abs(4S²-M)>1ᴇ⁻9
Goto 8
Pause
ClrHome
// Each value takes 5 characters in Str6 and Str7, and 6 in Str8. √( counts as one.
"0    1/2  √(2)/2√(3)/21    "→Str6
"0    √(3)/31    √(3)  UNDEF"→Str7
"UNDEF 2     √(2)   2√(3)/31     "→Str8
Disp "EXACT VALUES"
Disp "SIN="+sub(" ⁻",1+(S<0),1)+sub(Str6,5M+1,5)
Disp "COS="+sub(" ⁻",1+(C<0),1)+sub(Str6,5N+1,5)
Disp "TAN="+sub(" ⁻",1+(SC<0),1)+sub(Str7,5M+1,5)
Disp "CSC="+sub(" ⁻",1+(S<0),1)+sub(Str8,6M+1,6)
Disp "SEC="+sub(" ⁻",1+(C<0),1)+sub(Str8,6N+1,6)
Disp "COT="+sub(" ⁻",1+(SC<0),1)+sub(Str7,5N+1,5)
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
DelVar Str8
Menu("TRIG FUNCTIONS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
