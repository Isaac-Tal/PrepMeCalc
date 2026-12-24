// PrepMeCalc: Circle Toolkit (prgmCIRCLE)
// From the radius, diameter, circumference or area, finds the other three.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// X  value entered      M  X/M is the radius (0 when X is the area)
// R  radius             E  an answer divided by π, for the exact page
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("CIRCLE: GIVEN","RADIUS",A,"DIAMETER",B,"CIRCUMFERENCE",C,"AREA",D,"MAIN MENU",9)
Lbl A
1→M
ClrHome
Input "RADIUS=",X
Goto 2
Lbl B
2→M
ClrHome
Input "DIAMETER=",X
Goto 2
Lbl C
2π→M
ClrHome
Input "CIRCUMF=",X
Goto 2
Lbl D
0→M
ClrHome
Input "AREA=",X

Lbl 2
ClrHome
If imag(X)≠0
Goto 7
If X<1ᴇ⁻20 or X>1ᴇ20
Goto 7
If M=0
√(X/π)→R
If M≠0
X/M→R
Disp "RADIUS=",R,"DIAMETER=",2R,"CIRCUMFERENCE=",2πR
Pause
ClrHome
// R squared straight from the area keeps every digit. (R² would be the statistics variable.)
RR→E
If M=0
X/π→E
Disp "AREA=",πE

// Exact answers: shown when the number in front of π is a simple fraction.
{2R,E}→ʟPM
For(I,1,2)
  ʟPM(I)→E
  If E<1ᴇ5 and abs(round(3600E,0)-3600E)≤4ᴇ⁻9E
  Then
    If I=1
    Disp "CIRCUMF=π TIMES"
    If I=2
    Disp "AREA=π TIMES"
    Disp E►Frac
  End
End
Goto 8

Lbl 7
Disp "SIZES MUST BE","POSITIVE (1ᴇ⁻20","TO 1ᴇ20)"

Lbl 8
Pause
DelVar ʟPM
Menu("CIRCLE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
