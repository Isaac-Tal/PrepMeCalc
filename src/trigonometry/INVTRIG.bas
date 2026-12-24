// PrepMeCalc: Inverse Trigonometry (prgmINVTRIG)
// Finds the angle for a sin, cos, tan, csc, sec or cot value: the inverse function's answer, then every angle in one turn.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// F      function: 1 sin, 2 cos, 3 tan, 4 csc, 5 sec, 6 cot
// X      value as entered, then the matching sin, cos or tan
// P      principal angle in degrees (cot uses 0 to 180)
// Y,Z    all angles from 0 up to 360 degrees, smaller first
// T      nearest multiple of 15 degrees, then the second angle
// Str6 is temporary and deleted at the end.

Lbl 1
Menu("FIND ANGLE FROM","SIN",A,"COS",B,"TAN",C,"CSC",D,"SEC",E,"COT",F)
Lbl A
1→F
Goto 2
Lbl B
2→F
Goto 2
Lbl C
3→F
Goto 2
Lbl D
4→F
Goto 2
Lbl E
5→F
Goto 2
Lbl F
6→F

Lbl 2
ClrHome
"SINCOSTANCSCSECCOT"→Str6
Disp "INVERSE "+sub(Str6,3F-2,3)
Input "VALUE=",X
If imag(X)≠0
Goto 6
If F=3 or F=6
Goto 3
// 1ᴇ⁻10 allows for rounding in typed values such as √(2)²/2.
If F<3 and abs(X)-1>1ᴇ⁻10
Goto 4
If F>3 and 1-abs(X)>1ᴇ⁻10
Goto 5
If F>3
1/X→X
If abs(X)-1>0
X/abs(X)→X
If F=1 or F=4
90sin⁻¹(X)/sin⁻¹(1)→P
If F=2 or F=5
90cos⁻¹(X)/sin⁻¹(1)→P
Goto 7

Lbl 3
45tan⁻¹(X)/tan⁻¹(1)→P
If F=6
90-P→P

Lbl 7
// Remove rounding error in the last digit from special angles.
15round(P/15,0)→T
If abs(P-T)≤1ᴇ⁻12abs(P)
T→P
ClrHome
Disp "INVERSE ANSWER","DEGREES=",P,"RADIANS=",Pπ/180
Pause

P+180→T
If F=1 or F=4
180-P→T
If F=2 or F=5
360-P→T
P-360int(P/360)→P
T-360int(T/360)→T
min(P,T)→Y
max(P,T)→Z
ClrHome
Disp "ALL, 0 TO 360","ANGLE 1=",Y
If Y≠Z
Disp "ANGLE 2=",Z
Disp "ADD 360N FOR ALL"
Pause
ClrHome
Disp "SAME IN RADIANS","ANGLE 1/π=",Y/180►Frac
If Y≠Z
Disp "ANGLE 2/π=",Z/180►Frac
Goto 8

Lbl 4
ClrHome
Disp "NO SOLUTION","VALUE MUST BE","FROM ⁻1 TO 1"
Goto 8
Lbl 5
ClrHome
Disp "NO SOLUTION","VALUE MUST BE","⁻1 OR LESS, OR","1 OR MORE"
Goto 8
Lbl 6
ClrHome
Disp "USE A REAL","NUMBER"

Lbl 8
Pause
DelVar Str6
Menu("INVERSE TRIG","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
