// PrepMeCalc: 2D Geometry Toolkit (prgmGEOM2D)
// Area, perimeter and missing dimensions of 12 plane shapes.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z        0 one-size shapes, 1 rectangle, 2 parallelogram, 3 rhombus, 4 triangle, 5 kite,
//          6 trapezoid, 7 ellipse
// M        what is known: 1 dimensions, 2 area, 3 perimeter (all the sides if Z is 4 to 6)
// U,V      area is US² and perimeter VS for one-size shapes; area is UAB for the others
// A,B,C,D  dimensions      X  area or perimeter entered      S  side or radius
// K,P      area and perimeter, or 0 if the facts given do not settle it
// F,G,H    sides sent to Heron's formula      N  number of sides
// Str8, Str9  names of dimensions A and B, deleted at the end with ʟPM.

Lbl 1
1→A
1→B
1→C
1→D
1→X
1→M
0→Z
0→K
0→P
.5→U
Menu("2D SHAPES","SQUARE",A,"RECTANGLE",B,"TRIANGLE",C,"EQUILATERAL",D,"PARALLELOGRAM",E,"RHOMBUS",F,"MORE",2)
Lbl 2
Menu("2D SHAPES","TRAPEZOID",G,"KITE",H,"CIRCLE",I,"SEMICIRCLE",J,"ELLIPSE",K,"REGULAR POLY",L,"BACK",1)

// One size settles these shapes.
Lbl A
1→U
4→V
Goto M
Lbl D
√(3)/4→U
3→V
Lbl M
"SIDE="→Str8
Goto 3
Lbl I
π→U
2π→V
Goto R
Lbl J
π/2→U
π+2→V
Lbl R
"RADIUS="→Str8
Goto 3
Lbl L
ClrHome
Input "NO. OF SIDES=",N
ClrHome
If imag(N)≠0
Goto 6
If N<3 or N>1000
Goto 6
If fPart(N)≠0
Goto 6
N→V
// πʳ is 180 degrees in either angle mode.
N/(4tan(πʳ/N))→U
Goto M

// These need two sizes.
Lbl B
1→Z
1→U
"LENGTH="→Str8
"WIDTH="→Str9
Goto 3
Lbl E
2→Z
1→U
Goto W
Lbl C
4→Z
Lbl W
"BASE="→Str8
"HEIGHT="→Str9
If Z=2
Goto 3
Goto 4
Lbl F
3→Z
Goto X
Lbl H
5→Z
Lbl X
"DIAGONAL 1="→Str8
"DIAGONAL 2="→Str9
If Z=5
Goto 4
Lbl 3
Menu("GIVEN","DIMENSIONS",T,"AREA",O,"PERIMETER",S)
Lbl G
6→Z
"BASE 1="→Str8
"HEIGHT="→Str9
Lbl 4
Menu("GIVEN","DIMENSIONS",T,"AREA",O,"ALL SIDES",S)
Lbl K
7→Z
π→U
"SEMI-AXIS 1="→Str8
"SEMI-AXIS 2="→Str9
Menu("GIVEN","DIMENSIONS",T,"AREA",O)
Lbl O
2→M
Goto T
Lbl S
3→M

// Values not asked for stay 1 so that they pass the check at Lbl V.
Lbl T
ClrHome
If M=3 and Z≥4
Goto U
If M=2
Input "AREA=",X
If M=3
Input "PERIMETER=",X
If Z>0 or M=1
Input Str8,A
If Z=6
Input "BASE 2=",C
If Z>0 and M=1
Input Str9,B
If Z=2 and M=1
Input "SIDE 2=",C
Goto V
Lbl U
If Z=6
Disp "SIDES 1 AND 2","ARE PARALLEL"
Input "SIDE 1=",A
Input "SIDE 2=",B
If Z≠5
Input "SIDE 3=",C
If Z=5
Input "SYMMETRY AXIS=",C
If Z=6
Input "SIDE 4=",D
Lbl V
ClrHome
{A,B,C,D,X}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If min(ʟPM)<1ᴇ⁻20 or max(ʟPM)>1ᴇ20
Goto 7
If M=3 and Z≥4
Goto Y

If Z=0
Then
  A→S
  If M=2
  √(X/U)→S
  If M=3
  X/V→S
  If M≠1
  Disp Str8,S
  US²→K
  VS→P
End
If Z=0
Goto 9

If M=3 and X/2-A≤1ᴇ⁻12X
Goto 5
If Z=2 and M=1 and B-C>1ᴇ⁻12C
Goto 5
If Z=6
A+C→A
If M=2
X/(UA)→B
If M=3
X/2-A→B
// Half of each diagonal of a rhombus makes a right triangle with a side.
If M=3 and Z=3
√(B(X/2+A))→B
UAB→K
If Z=1
2(A+B)→P
If Z=2 and M=1
2(A+C)→P
If Z=3
2R►Pr(A,B)→P
If Z=7
Then
  // Ramanujan's second formula: an ellipse has no exact perimeter formula.
  3((A-B)/(A+B))²→S
  π(A+B)(1+S/(10+√(4-S)))→P
End
If Z=2 and M=3
Then
  "SIDE 2="→Str9
  0→K
End
If M≠1
Disp Str9,B
If Z=1
Disp "DIAGONAL=",R►Pr(A,B)
If Z=3
Disp "SIDE=",P/4
Goto 9

// Heron's formula. A trapezoid with a parallelogram cut away is a triangle with base abs(A-B).
Lbl Y
1→M
A→F
B→G
C→H
If Z=6
Then
  abs(A-B)→F
  C→G
  D→H
End
F+G+H→P
If min({P-2F,P-2G,P-2H})≤1ᴇ⁻12P
Goto 5
√(P(P-2F)(P-2G)(P-2H))/4→K
If Z=5
Then
  // The symmetry axis splits a kite into two equal triangles.
  2K→K
  2(A+B)→P
  Disp "OTHER DIAGONAL=",2K/C
End
If Z=6
Then
  2K/F→H
  (A+B)H/2→K
  A+B+C+D→P
  Disp "HEIGHT=",H
End

Lbl 9
If K>0 and M≠2
Disp "AREA=",K
If P>0 and M≠3
Disp "PERIMETER=",P
If Z=7
Disp "(PERIM. APPROX.)"
Goto 8

Lbl 5
Disp "THOSE SIZES DO","NOT MAKE ONE","SHAPE"
Goto 8
Lbl 6
Disp "SIDES MUST BE A","WHOLE NUMBER","FROM 3 TO 1000"
Goto 8
Lbl 7
Disp "SIZES MUST BE","POSITIVE (1ᴇ⁻20","TO 1ᴇ20)"

Lbl 8
Pause
DelVar ʟPM
DelVar Str8
DelVar Str9
Menu("2D SHAPES","AGAIN",1,"MAIN MENU",Q,"QUIT",0)
Lbl Q
Return
Lbl 0
Stop
