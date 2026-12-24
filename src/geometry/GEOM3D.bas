// PrepMeCalc: 3D Geometry Toolkit (prgmGEOM3D)
// Volume, lateral area and total surface area of 12 solids.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z        solid, set by the menus: 1 to 5 prisms, 6 to 9 pyramids, 10 to 12 balls and frustum
// A,B,C,D  sizes entered      N  number of sides of a regular base
// K,P      area and perimeter of the base      H  height
// Q        distance from the center of the base to an edge (for slant height)
// E        slant height, or 0      V,L,T  volume, lateral and total surface area
// ʟPM and Str9 are temporary and deleted at the end.

Lbl 1
Menu("3D SOLIDS","CUBE",A,"RECT PRISM",B,"TRIANG PRISM",C,"REGULAR PRISM",D,"CYLINDER",E,"CONE",F,"MORE",2)
Lbl 2
Menu("3D SOLIDS","SPHERE",G,"HEMISPHERE",H,"SQ PYRAMID",I,"RECT PYRAMID",J,"TRIANG PYRAMID",K,"CONE FRUSTUM",L,"BACK",1)
Lbl A
1→Z
Goto 3
Lbl B
2→Z
Goto 3
Lbl C
3→Z
Goto 3
Lbl D
4→Z
Goto 3
Lbl E
5→Z
Goto 3
Lbl F
6→Z
Goto 3
Lbl G
10→Z
Goto 3
Lbl H
11→Z
Goto 3
Lbl I
7→Z
Goto 3
Lbl J
8→Z
Goto 3
Lbl K
9→Z
Goto 3
Lbl L
12→Z

Lbl 3
ClrHome
1→A
1→B
1→C
1→H
3→N
0→E
If Z=9
Disp "BASE: EQUAL","SIDES. TIP ABOVE","THE CENTER"
If Z=1
Input "EDGE=",A
If Z=2 or Z=8
Input "LENGTH=",A
If Z=2 or Z=8
Input "WIDTH=",B
If Z=3
Input "BASE SIDE 1=",A
If Z=3
Input "BASE SIDE 2=",B
If Z=3
Input "BASE SIDE 3=",C
If Z=4
Input "NO. OF SIDES=",N
If Z=4 or Z=7 or Z=9
Input "BASE SIDE=",A
If Z=5 or Z=6 or Z=10 or Z=11
Input "RADIUS=",A
If Z=12
Input "RADIUS 1=",A
If Z=12
Input "RADIUS 2=",B
If Z≠1 and Z≠10 and Z≠11
Input "HEIGHT=",H
ClrHome
{A,B,C,H,N}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If min(ʟPM)<1ᴇ⁻20 or max(ʟPM)>1ᴇ20
Goto 7
If N<3 or N>1000
Goto 6
If fPart(N)≠0
Goto 6

// The base
If Z=1
A→H
If Z=1 or Z=7
A→B
AB→K
2(A+B)→P
A/2→Q
If Z=3
Then
  A+B+C→P
  (P-2A)(P-2B)(P-2C)→K
  If min({P-2A,P-2B,P-2C})≤1ᴇ⁻12P
  0→K
  √(PK)/4→K
End
If K=0
Goto 5
If Z=4 or Z=9
Then
  // πʳ is 180 degrees in either angle mode.
  NA→P
  A/(2tan(πʳ/N))→Q
  PQ/2→K
End
If Z=5 or Z=6
Then
  πA²→K
  2πA→P
  A→Q
End

If Z≤5
Then
  KH→V
  PH→L
  L+2K→T
End
If Z≥6 and Z≤9
Then
  KH/3→V
  R►Pr(H,Q)→E
  PE/2→L
  // A rectangular pyramid has two different slant heights.
  If Z=8
  AR►Pr(H,B/2)+BR►Pr(H,A/2)→L
  L+K→T
End
If Z=10
Then
  4πA³/3→V
  4πA²→T
End
If Z=11
Then
  2πA³/3→V
  2πA²→L
  3πA²→T
End
If Z=12
Then
  πH(A²+AB+B²)/3→V
  R►Pr(H,A-B)→E
  π(A+B)E→L
  L+πA²+πB²→T
End
Disp "VOLUME=",V
If Z≠10
Disp "LATERAL AREA=",L
Disp "TOTAL AREA=",T
Pause
If E≠0 and Z≠8
Then
  ClrHome
  Disp "SLANT HEIGHT=",E
  Pause
End
If Z=8
Then
  ClrHome
  Disp "SLANT HEIGHTS","ON LENGTH SIDE=",R►Pr(H,B/2),"ON WIDTH SIDE=",R►Pr(H,A/2)
  Pause
End
If Z<3
Then
  ClrHome
  Disp "SPACE DIAGONAL=",√(A²+B²+H²)
  Pause
End

// Exact answers for round solids: shown when the number in front of π is a simple fraction.
If Z≠5 and Z≠6 and Z<10
Goto 8
ClrHome
0→J
{V,L,T}/π→ʟPM
If Z=10
0→ʟPM(2)
"VOLUME  LAT. TOTAL"→Str9
For(I,1,3)
  ʟPM(I)→E
  If E≠0 and E<1ᴇ5 and abs(round(3600E,0)-3600E)≤4ᴇ⁻9E
  Then
    Disp sub(Str9,6I-5,6)+"=π TIMES"
    Disp E►Frac
    1→J
  End
End
If J
Pause
Goto 8

Lbl 5
Disp "THOSE BASE SIDES","DO NOT MAKE A","TRIANGLE"
Pause
Goto 8
Lbl 6
Disp "SIDES MUST BE A","WHOLE NUMBER","FROM 3 TO 1000"
Pause
Goto 8
Lbl 7
Disp "SIZES MUST BE","POSITIVE (1ᴇ⁻20","TO 1ᴇ20)"
Pause

Lbl 8
DelVar ʟPM
DelVar Str9
Menu("3D SOLIDS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
