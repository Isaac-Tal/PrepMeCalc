// PrepMeCalc: Angle Solver (prgmANGLES)
// Complements, supplements, and missing angles of triangles. All angles are in degrees.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// T      total: 90 or 180      X  angle entered
// A,B,C  angles of a triangle, or the parts of a ratio
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("ANGLES (DEGREES)","COMPLEMENTARY",A,"SUPPLEMENTARY",B,"TRIANGLE",C,"ISOSC: TOP",D,"ISOSC: BASE",E,"RATIO A:B:C",F,"MAIN MENU",9)
Lbl A
90→T
Goto 2
Lbl B
180→T
Lbl 2
ClrHome
Input "ANGLE=",X
If imag(X)≠0
Goto 7
If X≤0 or X≥T
Goto 7
If T=90
Disp "COMPLEMENT="
If T=180
Disp "SUPPLEMENT="
Disp T-X
Goto 8

Lbl C
180→T
ClrHome
Input "ANGLE A=",A
Input "ANGLE B=",B
180-A-B→C
Goto 3
Lbl D
180→T
ClrHome
Disp "ANGLE BETWEEN","THE EQUAL SIDES"
Input "ANGLE A=",A
(180-A)/2→B
B→C
Goto 3
Lbl E
90→T
ClrHome
Disp "ONE OF THE TWO","EQUAL ANGLES"
Input "ANGLE B=",B
B→C
180-2B→A
Goto 3
Lbl F
ClrHome
Disp "PARTS OF RATIO"
Input "A=",A
Input "B=",B
Input "C=",C
{A,B,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If min(ʟPM)<1ᴇ⁻20 or max(ʟPM)>1ᴇ20
Goto 6
180ʟPM/sum(ʟPM)→ʟPM
ʟPM(1)→A
ʟPM(2)→B
ʟPM(3)→C

Lbl 3
{A,B,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If min(ʟPM)≤0
Goto 7
ClrHome
Disp "ANGLE A=",A,"ANGLE B=",B,"ANGLE C=",C
Pause
ClrHome
Disp "EXTERIOR ANGLES","AT A=",180-A,"AT B=",180-B,"AT C=",180-C
Pause
ClrHome
max(ʟPM)-90→X
If abs(X)≤1ᴇ⁻9
Disp "RIGHT TRIANGLE"
If X<⁻1ᴇ⁻9
Disp "ACUTE TRIANGLE"
If X>1ᴇ⁻9
Disp "OBTUSE TRIANGLE"
Goto 8

Lbl 6
ClrHome
Disp "PARTS MUST BE","POSITIVE (1ᴇ⁻20","TO 1ᴇ20)"
Goto 8
Lbl 7
ClrHome
Disp "ANGLES MUST BE","ABOVE 0"
If T=90
Disp "AND BELOW 90"
If T=180
Disp "WITH A TOTAL","BELOW 180"

Lbl 8
Pause
DelVar ʟPM
Menu("ANGLES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
