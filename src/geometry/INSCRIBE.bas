// PrepMeCalc: Inscribed Angle Solver (prgmINSCRIBE)
// Central angles, inscribed angles and arcs; chords, secants and tangents; cyclic quadrilaterals.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// M    tool (1 to 6, in menu order)      A,B  values entered, in degrees
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("CIRCLE ANGLES","CENTRAL ANGLE",A,"INSCRIBED ANG",B,"ARC",C,"CHORDS CROSS",D,"SECANT/TANGENT",E,"QUAD IN CIRCLE",F,"MAIN MENU",9)
Lbl A
1→M
Goto 2
Lbl B
2→M
Goto 2
Lbl C
3→M
Goto 2
Lbl D
4→M
Goto 2
Lbl E
5→M
Goto 2
Lbl F
6→M
Lbl 2
ClrHome
1→B
Disp "USE DEGREES"
If M=1
Input "CENTRAL=",A
If M=2
Input "INSCRIBED=",A
If M=3
Input "ARC=",A
If M=4
Disp "TWO ARCS FACING","THE ANGLE"
If M=4
Input "ARC 1=",A
If M=5
Input "FAR ARC=",A
If M=5
Input "NEAR ARC=",B
If M=4
Input "ARC 2=",B
If M=6
Disp "TWO NEIGHBORING","ANGLES"
If M=6
Input "ANGLE A=",A
If M=6
Input "ANGLE B=",B
ClrHome
{A,B}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If min(ʟPM)≤0
Goto 7
If M=4
Goto 4
If M=5
Goto 5
If M=6
Goto 6
If M=2
2A→A
If A≥360
Goto 7
Disp "ARC=",A,"CENTRAL ANGLE=",A,"INSCRIBED ANGLE=",A/2
Pause
ClrHome
Disp "REST OF CIRCLE=",360-A
If A=180
Disp "THE ARC IS A","SEMICIRCLE, SO","INSCRIBED ANGLES","ARE RIGHT ANGLES"
Goto 8

Lbl 4
If A+B≥360
Goto 7
Disp "ANGLE=",(A+B)/2,"ANGLE BESIDE IT=",180-(A+B)/2
Goto 8
// Outside angle: half the difference. Two tangents have arcs that total 360.
Lbl 5
If A≤B or A+B>360
Goto 3
Disp "OUTSIDE ANGLE=",(A-B)/2
Goto 8
Lbl 3
Disp "FAR ARC MUST BE","LARGER, AND BOTH","AT MOST 360","TOGETHER"
Goto 8
Lbl 6
If max(A,B)≥180
Goto 7
Disp "OPPOSITE ANGLES","ADD TO 180:","ANGLE C=",180-A,"ANGLE D=",180-B
Goto 8

Lbl 7
Disp "VALUES MUST BE","ABOVE 0"
If M=1 or M=3
Disp "AND BELOW 360"
If M=2 or M=6
Disp "AND BELOW 180"
If M=4
Disp "WITH A TOTAL","BELOW 360"

Lbl 8
Pause
DelVar ʟPM
Menu("INSCRIBED ANGLE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
