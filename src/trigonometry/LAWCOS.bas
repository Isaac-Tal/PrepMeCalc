// PrepMeCalc: Law of Cosines (prgmLAWCOS)
// Solves a triangle from two sides and the angle between them (SAS) or from three sides (SSS).
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,C  angles in degrees        D,E,F  sides across from A, B and C
// S      half the perimeter       T  longest side
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("LAW OF COSINES","SAS",2,"SSS",3)
Lbl 2
ClrHome
Disp "SAS, IN DEGREES","ANGLE C IS","BETWEEN A AND B"
Input "SIDE A=",D
Input "SIDE B=",E
Input "ANGLE C=",C
{D,E,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If min(ʟPM)<1ᴇ⁻9 or max(ʟPM)>1ᴇ30
Goto 6
If C≥180
Goto 7
// Same as D²+E²-2DEcos(C), but keeps its digits when C is small.
√((D-E)²+4DEsin((C/2)°)²)→F
Goto 4

Lbl 3
ClrHome
Disp "SSS"
Input "SIDE A=",D
Input "SIDE B=",E
Input "SIDE C=",F
{D,E,F}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If min(ʟPM)<1ᴇ⁻9 or max(ʟPM)>1ᴇ30
Goto 6
max(ʟPM)→T
If sum(ʟPM)-2T≤1ᴇ⁻12T
Goto 5
sum(ʟPM)/2→S
// Half-angle form of the law of cosines. Dividing by R►Pθ(0,1) works in both angle modes.
180R►Pθ(√(S(S-F)),√((S-D)(S-E)))/R►Pθ(0,1)→C

Lbl 4
// The first argument is E-Dcos(C), again written to keep its digits when C is small.
90R►Pθ(E-D+2Dsin((C/2)°)²,Dsin(C°))/R►Pθ(0,1)→A
180-A-C→B
ClrHome
Disp "SIDE A=",D,"SIDE B=",E,"SIDE C=",F
Pause
ClrHome
Disp "IN DEGREES","ANGLE A=",A,"ANGLE B=",B,"ANGLE C=",C
Pause
ClrHome
Disp "AREA=",DEsin(C°)/2,"PERIMETER=",D+E+F
Goto 8

Lbl 5
ClrHome
Disp "NO SOLUTION","THE LONGEST SIDE","MUST BE LESS","THAN THE OTHER","TWO ADDED"
Goto 8
Lbl 6
ClrHome
Disp "ALL INPUTS MUST","BE POSITIVE","(1ᴇ⁻9 TO 1ᴇ30)"
Goto 8
Lbl 7
ClrHome
Disp "ANGLE C MUST BE","LESS THAN 180"

Lbl 8
Pause
DelVar ʟPM
Menu("LAW OF COSINES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
