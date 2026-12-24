// PrepMeCalc: Degree & Radian Converter (prgmDEGRAD)
// Converts between degrees, radians and multiples of π.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// X  number as entered      D  degrees      R  radians      K  R/π

Lbl 1
Menu("DEGREES/RADIANS","FROM DEGREES",2,"FROM RADIANS",3,"FROM K*π",4)
Lbl 2
ClrHome
Disp "FROM DEGREES"
Input "DEGREES=",X
If imag(X)≠0
Goto 6
If abs(X)≥1ᴇ90
Goto 7
X→D
X/180→K
Kπ→R
Goto 5
Lbl 3
ClrHome
Disp "FROM RADIANS"
Input "RADIANS=",X
If imag(X)≠0
Goto 6
If abs(X)≥1ᴇ90
Goto 7
X→R
X/π→K
180K→D
Goto 5
Lbl 4
ClrHome
Disp "RADIANS=K*π","FOR 5π/6, K=5/6"
Input "K=",X
If imag(X)≠0
Goto 6
If abs(X)≥1ᴇ90
Goto 7
X→K
Kπ→R
180K→D

Lbl 5
ClrHome
Disp "DEGREES=",D,"RADIANS=",R,"MULTIPLE OF π=",K►Frac
Goto 8

Lbl 6
ClrHome
Disp "USE A REAL","NUMBER"
Goto 8
Lbl 7
ClrHome
Disp "NUMBER IS TOO","LARGE"

Lbl 8
Pause
Menu("DEGREES/RADIANS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
