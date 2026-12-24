// PrepMeCalc: Triangle Solver (prgmTRIANGLE)
// Solves a triangle from SSS, SAS, ASA, AAS or SSA, including the case with two answers.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// M      what is known (1 to 5, in menu order)
// A,B,C  sides      U,V,W  angles across from A, B and C, in degrees
// N      number of solutions      K  solution being shown
// P      perimeter      X,Y  working values
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("TRIANGLE: GIVEN","3 SIDES (SSS)",A,"SAS",B,"ASA",C,"AAS",D,"SSA",E,"MAIN MENU",9)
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
1→A
1→B
1→C
1→U
1→V
1→W
1→N
1→K
If M>1
Disp "ANGLES IN DEG.","ANGLE A IS","ACROSS SIDE A"
If M≠3
Input "SIDE A=",A
If M≤2 or M=5
Input "SIDE B=",B
If M=1 or M=3
Input "SIDE C=",C
If M≥3
Input "ANGLE A=",U
If M=3 or M=4
Input "ANGLE B=",V
If M=2
Input "ANGLE C=",W
ClrHome
{A,B,C,U,V,W}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If min(ʟPM)<1ᴇ⁻20 or max(ʟPM)>1ᴇ20
Goto 7
If min({U,V,W})<1ᴇ⁻6 or max(W,U+V(M≠5))>179.999999
Goto 6
If M=1
Then
  A+B+C→P
  min({P-2A,P-2B,P-2C})→X
  0→N
  If X>1ᴇ⁻12P
  Then
    1→N
    // Half-angle formula: stays accurate for very thin triangles.
    90tan⁻¹(√((P-2B)(P-2C)/(P(P-2A))))/tan⁻¹(1)→U
    90tan⁻¹(√((P-2A)(P-2C)/(P(P-2B))))/tan⁻¹(1)→V
    180-U-V→W
  End
End
If M=2
Then
  B-Acos(W°)→X
  Asin(W°)→Y
  R►Pr(X,Y)→C
  45R►Pθ(X,Y)/tan⁻¹(1)→U
  180-U-W→V
End
If M=3 or M=4
180-U-V→W
If M=3
Then
  Csin(U°)/sin(W°)→A
  Csin(V°)/sin(W°)→B
End
If M=4
Then
  Asin(V°)/sin(U°)→B
  Asin(W°)/sin(U°)→C
End
If M=5
Then
  // Y is the height from C. Side A must reach it.
  Bsin(U°)→Y
  If abs(A-Y)≤1ᴇ⁻11B
  Y→A
  If A<Y or (U≥90 and A≤B)
  Then
    0→N
  Else
    90sin⁻¹(Y/A)/sin⁻¹(1)→V
    If U<90 and A<B and A≠Y
    2→N
    180-U-V→W
    Asin(W°)/sin(U°)→C
  End
End
If N=0
Goto 5

Lbl 3
ClrHome
If N=2
Disp "SOLUTION "+sub("12",K,1)+" OF 2"
Disp "SIDE A=",A,"SIDE B=",B,"SIDE C=",C
Pause
ClrHome
Disp "ANGLE A=",U,"ANGLE B=",V,"ANGLE C=",W
Pause
ClrHome
Disp "AREA=",ABsin(W°)/2,"PERIMETER=",A+B+C
If K=N
Goto 8
Pause
// Second triangle: angle B is the supplement of the first one.
2→K
180-V→V
180-U-V→W
Asin(W°)/sin(U°)→C
Goto 3

Lbl 5
Disp "NO SOLUTION","THESE SIZES DO","NOT MAKE A","TRIANGLE"
Goto 8
Lbl 6
Disp "ANGLES MUST BE","ABOVE 0 AND ADD","TO LESS THAN 180"
Goto 8
Lbl 7
Disp "SIZES MUST BE","POSITIVE (1ᴇ⁻20","TO 1ᴇ20)"

Lbl 8
Pause
DelVar ʟPM
Menu("TRIANGLE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
