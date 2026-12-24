// PrepMeCalc: Right Triangle Solver (prgmRTTRI)
// Pythagorean theorem and trigonometry: finds every side and angle from any two facts.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// M      what is known (1 to 5, in menu order)
// A,B    legs       C  hypotenuse      U,V  angles across from A and B, in degrees
// S,N    exact missing side S√(N)      L,I,T  factoring
// ʟPM and Str6 are temporary and deleted at the end.

Lbl 1
Menu("RIGHT TRI: GIVEN","TWO LEGS",A,"LEG+HYPOTENUSE",B,"LEG+OPP ANGLE",C,"LEG+ADJ ANGLE",D,"HYP+ANGLE",E,"MAIN MENU",9)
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
2→C
45→U
If M≤4
Input "LEG A=",A
If M=1
Input "LEG B=",B
If M=2 or M=5
Input "HYPOTENUSE=",C
If M≥3
Disp "IN DEGREES:"
If M=3 or M=5
Input "ANGLE A=",U
If M=4
Input "ANGLE B=",U
ClrHome
{A,B,C,U}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If min(ʟPM)<1ᴇ⁻20 or max(ʟPM)>1ᴇ20
Goto 7
If U<1ᴇ⁻6 or U>89.999999
Goto 6
If M=2 and C-A≤1ᴇ⁻12C
Goto 5
If M=4
90-U→U
If M=1
R►Pr(A,B)→C
If M=2
√((C-A)(C+A))→B
If M≤2
45R►Pθ(B,A)/tan⁻¹(1)→U
If M=5
Csin(U°)→A
If M=3 or M=4
A/sin(U°)→C
If M≥3
Ccos(U°)→B
90-U→V
Disp "LEG A=",A,"LEG B=",B,"HYPOTENUSE=",C
Pause

// Exact missing side as S√(N), when the known sides are whole numbers.
0→L
If M=1
A²+B²→L
If M=2
(C-A)(C+A)→L
If M>2 or fPart(A)≠0 or fPart(B)≠0 and M=1 or fPart(C)≠0 and M=2 or L≥1ᴇ7
Goto 3
1→S
1→N
2→I
While I³≤L
  While fPart(L/I²)=0
    L/I²→L
    SI→S
  End
  If fPart(L/I)=0
  Then
    L/I→L
    NI→N
  End
  I+1→I
End
// What is left is 1, a prime, a prime squared, or two different primes.
round(√(L),0)→T
If T²=L
Then
  ST→S
Else
  NL→N
End
If N=1
Goto 3
// Build the text from right to left, one digit at a time.
")"→Str6
Repeat N=0
  sub("0123456789",round(10fPart(N/10),0)+1,1)+Str6→Str6
  int(N/10)→N
End
"√("+Str6→Str6
If S>1
Then
  Repeat S=0
    sub("0123456789",round(10fPart(S/10),0)+1,1)+Str6→Str6
    int(S/10)→S
  End
End
ClrHome
Disp "EXACT VALUE"
If M=1
Disp "HYPOTENUSE="
If M=2
Disp "LEG B="
Disp Str6
Pause

Lbl 3
ClrHome
Disp "ANGLE A=",U,"ANGLE B=",V
Pause
ClrHome
Disp "SIN A=COS B="
Disp A/C►Frac
Disp "COS A=SIN B="
Disp B/C►Frac
Disp "TAN A="
Disp A/B►Frac
Pause
ClrHome
Disp "AREA=",AB/2,"PERIMETER=",A+B+C
Goto 8

Lbl 5
Disp "NO SOLUTION","THE HYPOTENUSE","MUST BE LONGER","THAN THE LEG"
Goto 8
Lbl 6
Disp "ANGLE MUST BE","BETWEEN 0 AND 90"
Goto 8
Lbl 7
Disp "SIZES MUST BE","POSITIVE (1ᴇ⁻20","TO 1ᴇ20)"

Lbl 8
Pause
DelVar ʟPM
DelVar Str6
Menu("RIGHT TRIANGLE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
