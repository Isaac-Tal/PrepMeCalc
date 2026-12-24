// PrepMeCalc: Polygon Solver (prgmPOLYGON)
// Sides, angle sum, diagonals, and the angles of a regular polygon, from any one of them.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// M  what is known (1 to 5, in menu order)      X  value entered
// N  number of sides                           E  rounding error allowed in N
// J  1 if a rounded angle was matched to the nearest polygon

Lbl 1
Menu("POLYGON: GIVEN","SIDES",A,"ANGLE SUM",B,"INTERIOR ANGLE",C,"EXTERIOR ANGLE",D,"DIAGONALS",E,"MAIN MENU",9)
Lbl A
1→M
ClrHome
Input "SIDES=",X
Goto 2
Lbl B
2→M
ClrHome
Input "SUM (DEG)=",X
Goto 2
Lbl C
3→M
ClrHome
Disp "REGULAR POLYGON"
Input "ANGLE (DEG)=",X
Goto 2
Lbl D
4→M
ClrHome
Disp "REGULAR POLYGON"
Input "ANGLE (DEG)=",X
Goto 2
Lbl E
5→M
ClrHome
Input "DIAGONALS=",X

Lbl 2
ClrHome
0→N
If imag(X)≠0
Goto 7
If X<0 or X>1ᴇ12
Goto 7
If M=1
X→N
If M=2
X/180+2→N
If M=3 and X<179.9999
360/(180-X)→N
If M=4 and X>.0001
360/X→N
If M=5
(3+√(9+8X))/2→N
// People type angles rounded, such as 128.57, so those may miss a whole N slightly.
1ᴇ⁻11N→E
abs(N-round(N,0))>E→J
If M=3 or M=4
.005→E
If abs(N-round(N,0))>E or N<2.99 or N>1000000
Goto 7
round(N,0)→N
If J
Disp "NEAREST MATCH:"
Disp "SIDES=",N,"ANGLE SUM=",180(N-2),"DIAGONALS=",N(N-3)/2
Pause
ClrHome
Disp "IF REGULAR,","EACH INTERIOR=",180-360/N,"EACH EXTERIOR=",360/N,"EXTERIOR SUM=",360
Goto 8

Lbl 7
Disp "NO POLYGON WITH","3 TO 1000000","SIDES HAS THAT","VALUE"

Lbl 8
Pause
Menu("POLYGON ANGLES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
