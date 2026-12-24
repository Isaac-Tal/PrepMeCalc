// PrepMeCalc: Numerical Integration (prgmINTEGRAL)
// Estimates the integral of F(X) from A to B and says when the estimate has not settled.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Str0   F(X) as typed          A,B  limits
// N      number of strips, doubled each round    H  half the width of a strip
// ʟPMX, ʟPMW  4-point Gauss-Legendre points and weights. The points are irrational,
//        so they miss the ends and whole-number gaps in F.
// S,G    new sums of F and abs(F)     L,M  sums from the round before
// E      1 when two rounds agree      I,J,X,Y  loop and sample values

Lbl 1
ClrHome
Disp "INTEGRALS","F MUST EXIST","FROM A TO B"
If sin(π)>.01
Disp "USE RADIAN MODE"
Input "F(X)=",Str0
Input "FROM A=",A
Input "TO B=",B
If imag(A)≠0 or imag(B)≠0
Goto 6
If max(abs(A),abs(B))≥1ᴇ9
Goto 7
ClrHome
If A=B
Disp "SAME LIMITS","INTEGRAL=",0
If A=B
Goto 8
Disp "WORKING"
√((3-2√(1.2))/7)→X
√((3+2√(1.2))/7)→Y
{⁻Y,⁻X,X,Y}→ʟPMX
(18+√(30))/36→X
{1-X,X,X,1-X}→ʟPMW
3→N
0→S
0→G
0→E
Repeat E or N>90
  S→L
  G→M
  0→S
  0→G
  (B-A)/(2N)→H
  For(I,1,N)
    For(J,1,4)
      A+H(2I-1+ʟPMX(J))→X
      expr(Str0)→Y
      S+ʟPMW(J)Y→S
      G+ʟPMW(J)abs(Y)→G
    End
  End
  SH→S
  Gabs(H)→G
  // The second test catches areas that grow without end but cancel out, as for 1/X from ⁻1 to 1.
  N>3 and abs(S-L)≤1ᴇ⁻10*G and abs(G-M)≤.05G→E
  2N→N
End
If abs(S)≤1ᴇ⁻12*G
0→S
ClrHome
If E=0
Goto 4
Disp "INTEGRAL IS","ABOUT=",S,"AVERAGE VALUE","ABOUT=",S/(B-A)
Goto 8
Lbl 4
Disp "DID NOT SETTLE:","MAY BE INFINITE","OR NOT EXIST","ROUGH ESTIMATE=",S,"CHANGE=",abs(S-L)
Goto 8
Lbl 6
ClrHome
Disp "LIMITS MUST BE","REAL NUMBERS"
Goto 8
Lbl 7
ClrHome
Disp "LIMITS MUST BE","UNDER 1ᴇ9"

Lbl 8
Pause
DelVar ʟPMX
DelVar ʟPMW
DelVar Str0
Menu("INTEGRALS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
