// PrepMeCalc: Arc & Sector Solver (prgmARCSECT)
// From any two of radius, central angle, arc length and sector area, finds the others.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// M  which two are known (1 to 6, in menu order)
// R  radius      T  central angle in radians      U  180/π if the angle is typed in degrees, else 1
// L  arc length  K  sector area                   E  an answer divided by π, for the exact page
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("ARC+SECTOR GIVEN","RADIUS+ANGLE",A,"RADIUS+ARC",B,"RADIUS+AREA",C,"ANGLE+ARC",D,"ANGLE+AREA",E,"ARC+AREA",F,"MAIN MENU",9)
Lbl A
1→M
Goto 2
Lbl B
2→M
Goto 4
Lbl C
3→M
Goto 4
Lbl D
4→M
Goto 2
Lbl E
5→M
Goto 2
Lbl F
6→M
Goto 4

Lbl 2
Menu("ANGLE UNIT","DEGREES",3,"RADIANS",4)
Lbl 3
180/π→U
Goto 5
Lbl 4
1→U
Lbl 5
ClrHome
1→R
1→T
1→L
1→K
If M≤3
Input "RADIUS=",R
If M=2 or M=4 or M=6
Input "ARC LENGTH=",L
If M=3 or M≥5
Input "SECTOR AREA=",K
If (M=1 or M=4 or M=5) and U=1
Input "ANGLE (RAD)=",T
If (M=1 or M=4 or M=5) and U≠1
Input "ANGLE (DEG)=",T
ClrHome
{R,T,L,K}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If min(ʟPM)<1ᴇ⁻20 or max(ʟPM)>1ᴇ20
Goto 7
T/U→T
If M=2
L/R→T
If M=3
2K/(RR)→T
If M=4
L/T→R
If M=5
√(2K/T)→R
If M=6
Then
  2K/L→R
  L/R→T
End
// A central angle cannot pass a full turn, 2π.
If T>6.2831853072
Goto 6
If M≠2 and M≠4 and M≠6
RT→L
If M≠3 and M≠5 and M≠6
RL/2→K
Disp "RADIUS=",R,"ANGLE (DEG)=",180T/π,"ANGLE (RAD)=",T
Pause
ClrHome
Disp "ARC LENGTH=",L,"SECTOR AREA=",K
Pause

// Exact answers: shown when the number in front of π is a simple fraction.
0→J
For(I,1,2)
  L/π→E
  If I=2
  K/π→E
  If E<1ᴇ5 and abs(round(3600E,0)-3600E)≤4ᴇ⁻9E
  Then
    If J=0
    ClrHome
    If J=0
    Disp "EXACT VALUES"
    1→J
    If I=1
    Disp "ARC=π TIMES"
    If I=2
    Disp "AREA=π TIMES"
    Disp E►Frac
  End
End
If J
Pause
Goto 8

Lbl 6
Disp "NOT POSSIBLE:","THE ANGLE WOULD","PASS 360 DEGREES"
Pause
Goto 8
Lbl 7
Disp "VALUES MUST BE","POSITIVE (1ᴇ⁻20","TO 1ᴇ20)"
Pause

Lbl 8
DelVar ʟPM
Menu("ARC AND SECTOR","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
