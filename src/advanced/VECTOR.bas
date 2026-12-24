// PrepMeCalc: Vector Toolkit (prgmVECTOR)
// One vector: magnitude, direction, unit vector. Two: dot product, angle, cross product, sum.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// T      1 for one vector, 2 for two    N  number of components, 2 or 3
// A,B,C  components being typed         ʟPMU, ʟPMV  the vectors, always 3 long
// ʟPMW   cross product or display list  K  loop counter
// L,M    magnitudes                     D  dot product
// Q      right angle in the user's mode, to convert any angle to degrees
// P      size of the cross product divided by LM (sine of the angle)

Lbl 1
Menu("VECTOR TOOLKIT","ONE 2D VECTOR",A,"ONE 3D VECTOR",B,"TWO 2D VECTORS",C,"TWO 3D VECTORS",D,"MAIN MENU",9,"QUIT",0)
Lbl A
1→T
2→N
Goto 2
Lbl B
1→T
3→N
Goto 2
Lbl C
2→T
2→N
Goto 2
Lbl D
2→T
3→N

Lbl 2
sin⁻¹(1)→Q
{0,0,0}→ʟPMV
For(K,1,T)
  ClrHome
  If K=1
  Disp "VECTOR U"
  If K=2
  Disp "VECTOR V"
  Input "X=",A
  Input "Y=",B
  0→C
  If N=3
  Input "Z=",C
  If K=1
  {A,B,C}→ʟPMU
  If K=2
  {A,B,C}→ʟPMV
End
ClrHome
augment(ʟPMU,ʟPMV)→ʟPMW
If max(abs(imag(ʟPMW)))>0
Goto 6
If max(abs(ʟPMW))≥1ᴇ20 or sum(ʟPMW≠0 and abs(ʟPMW)<1ᴇ⁻20)
Goto 7
√(sum(ʟPMU²))→L
√(sum(ʟPMV²))→M
If T=2
Goto 3

Disp "MAGNITUDE=",L
If max(abs(fPart(ʟPMU)))=0 and fPart(L)≠0 and L²<1ᴇ10
Disp "SQUARE ROOT OF=",round(L²,0)
If L=0
Disp "ZERO VECTOR HAS","NO DIRECTION"
If L=0
Goto 8
Pause
ClrHome
If N=2
Then
  R►Pθ(A,B)/Q→D
  If D<0
  D+4→D
  Disp "DIRECTION IN","DEGREES=",90D,"RADIANS=",Dπ/2
Else
  // min and max keep rounding error out of the inverse cosine.
  90cos⁻¹(max(⁻1,min(1,ʟPMU/L)))/Q→ʟPMW
  Disp "DEGREES FROM","X AXIS=",ʟPMW(1),"Y AXIS=",ʟPMW(2),"Z AXIS=",ʟPMW(3)
End
Pause
ClrHome
ʟPMU/L→ʟPMW
N→dim(ʟPMW)
Disp "UNIT VECTOR="
Pause ʟPMW
Goto 5

Lbl 3
sum(ʟPMUʟPMV)→D
If abs(D)≤1ᴇ⁻13*LM
0→D
Disp "DOT PRODUCT=",D,"SIZE OF U=",L,"SIZE OF V=",M
Pause
ClrHome
ʟPMU(2)ʟPMV(3)-ʟPMU(3)ʟPMV(2)→A
ʟPMU(3)ʟPMV(1)-ʟPMU(1)ʟPMV(3)→B
ʟPMU(1)ʟPMV(2)-ʟPMU(2)ʟPMV(1)→C
{A,B,C}→ʟPMW
// Cross product parts this small are rounding error.
ʟPMW*(abs(ʟPMW)>1ᴇ⁻13*LM)→ʟPMW
If LM=0
Disp "A ZERO VECTOR","HAS NO ANGLE"
If LM=0
Goto 4
√(sum(ʟPMW²))/(LM)→P
R►Pθ(D/(LM),P)/Q→K
Disp "ANGLE BETWEEN","DEGREES=",90K,"RADIANS=",Kπ/2
If D=0
Disp "PERPENDICULAR"
If P=0 and D>0
Disp "SAME DIRECTION"
If P=0 and D<0
Disp "OPPOSITE WAYS"
Lbl 4
Pause
ClrHome
If N=3
Disp "CROSS PRODUCT="
If N=3
Pause ʟPMW
ClrHome
ʟPMU+ʟPMV→ʟPMW
N→dim(ʟPMW)
Disp "U+V="
Pause ʟPMW
ʟPMU-ʟPMV→ʟPMW
N→dim(ʟPMW)
Disp "U-V="
Pause ʟPMW
Goto 5

Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
Lbl 5
DelVar ʟPMU
DelVar ʟPMV
DelVar ʟPMW
Menu("VECTOR TOOLKIT","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
