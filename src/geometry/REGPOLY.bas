// PrepMeCalc: Regular Polygon Solver (prgmREGPOLY)
// From the number of sides and any one size, finds side, apothem, radius, perimeter and area.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N  number of sides      M  which size is known (1 to 5, in menu order)
// X  size entered         S  side
// T  tan(180/N degrees)   H  sin(180/N degrees)
// K  area                 E  an answer divided by √(3), for the exact page

Lbl 1
ClrHome
Disp "REGULAR POLYGON"
Input "SIDES=",N
If imag(N)≠0
Goto 6
If N<3 or N>1000
Goto 6
If fPart(N)≠0
Goto 6
// πʳ is 180 degrees in either angle mode.
tan(πʳ/N)→T
sin(πʳ/N)→H
Menu("REGULAR: GIVEN","SIDE",A,"APOTHEM",B,"RADIUS",C,"PERIMETER",D,"AREA",E)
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
Lbl 2
ClrHome
If M=1
Input "SIDE=",X
If M=2
Input "APOTHEM=",X
If M=3
Input "RADIUS=",X
If M=4
Input "PERIMETER=",X
If M=5
Input "AREA=",X
ClrHome
If imag(X)≠0
Goto 7
If X<1ᴇ⁻20 or X>1ᴇ20
Goto 7
X→S
If M=2
2XT→S
If M=3
2XH→S
If M=4
X/N→S
If M=5
√(4XT/N)→S
NS²/(4T)→K
Disp "SIDE=",S,"APOTHEM=",S/(2T),"RADIUS=",S/(2H)
Pause
ClrHome
Disp "PERIMETER=",NS,"AREA=",K
// Triangles and hexagons often have √(3) in the area.
K/√(3)→E
If (N=3 or N=6) and E<1ᴇ5 and abs(round(3600E,0)-3600E)≤4ᴇ⁻9E
Then
  Disp "EXACT AREA=","√(3) TIMES"
  Disp E►Frac
End
Goto 8

Lbl 6
ClrHome
Disp "SIDES MUST BE A","WHOLE NUMBER","FROM 3 TO 1000"
Goto 8
Lbl 7
Disp "SIZES MUST BE","POSITIVE (1ᴇ⁻20","TO 1ᴇ20)"

Lbl 8
Pause
Menu("REGULAR POLYGON","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
