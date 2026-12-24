// PrepMeCalc: Law of Sines (prgmLAWSINES)
// Solves a triangle from two angles and a side, or from two sides and an angle not between them (0, 1 or 2 triangles).
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,C  angles in degrees        D,E,F  sides across from A, B and C
// K      side divided by the sine of the angle across from it
// S      sine of B in the SSA case
// N      number of triangles      I  triangle being shown
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("LAW OF SINES","AAS",2,"ASA",3,"SSA",4)
Lbl 2
ClrHome
Disp "AAS, IN DEGREES","SIDE A IS ACROSS","FROM ANGLE A"
Input "ANGLE A=",A
Input "ANGLE B=",B
Input "SIDE A=",D
{A,B,D}→ʟPM
0→F
Goto 5
Lbl 3
ClrHome
Disp "ASA, IN DEGREES","SIDE C IS","BETWEEN A AND B"
Input "ANGLE A=",A
Input "ANGLE B=",B
Input "SIDE C=",F
{A,B,F}→ʟPM
Lbl 5
If max(abs(imag(ʟPM)))>0
Goto 6
If min(ʟPM)<1ᴇ⁻9 or max(ʟPM)>1ᴇ30
Goto 6
180-A-B→C
If C<1ᴇ⁻9
Goto 7
1→N
If F=0
D/sin(A°)→K
If F≠0
F/sin(C°)→K
Goto A

Lbl 4
ClrHome
Disp "SSA, IN DEGREES","SIDE A IS ACROSS","FROM ANGLE A"
Input "ANGLE A=",A
Input "SIDE A=",D
Input "SIDE B=",E
{A,D,E}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If min(ʟPM)<1ᴇ⁻9 or max(ʟPM)>1ᴇ30
Goto 6
If A≥180
Goto 7
D/sin(A°)→K
E/K→S
// A right or obtuse angle must be across from the longest side.
If S-1>1ᴇ⁻12 or (A≥90 and D-E≤0)
Goto B
// The side just reaches: B is a right angle, apart from rounding error.
If abs(S-1)≤1ᴇ⁻12
1→S
90sin⁻¹(S)/sin⁻¹(1)→B
180-A-B→C
If C≤0
Goto B
1+(A<90 and S-1<0 and E-D>0)→N

Lbl A
1→I
Lbl C
Ksin(A°)→D
Ksin(B°)→E
Ksin(C°)→F
ClrHome
If N=1
Disp "1 TRIANGLE"
If N=2 and I=1
Disp "2 TRIANGLES: 1ST"
If I=2
Disp "2ND TRIANGLE"
Disp "ANGLE A=",A,"ANGLE B=",B,"ANGLE C=",C
Pause
ClrHome
Disp "SIDE A=",D,"SIDE B=",E,"SIDE C=",F
Pause
ClrHome
Disp "AREA=",DEsin(C°)/2,"PERIMETER=",D+E+F
If I=N
Goto 8
Pause
2→I
180-B→B
180-A-B→C
Goto C

Lbl B
ClrHome
Disp "NO SOLUTION","SIDE A IS TOO","SHORT TO MAKE","A TRIANGLE"
Goto 8
Lbl 6
ClrHome
Disp "ALL INPUTS MUST","BE POSITIVE","(1ᴇ⁻9 TO 1ᴇ30)"
Goto 8
Lbl 7
ClrHome
Disp "ANGLES MUST ADD","TO LESS THAN 180"

Lbl 8
Pause
DelVar ʟPM
Menu("LAW OF SINES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
