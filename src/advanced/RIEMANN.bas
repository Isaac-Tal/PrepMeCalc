// PrepMeCalc: Riemann Sums (prgmRIEMANN)
// Left, right, midpoint and trapezoidal sums of F(X) from A to B with N equal strips.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Str0  F(X) as typed     A,B,N  interval and number of strips
// T     tool: 1 left, 2 right, 3 midpoint, 4 trapezoid, 5 all four
// H     strip width       K  position in strips from A; halves are midpoints
// S,M   sums of F at the strip edges and at the midpoints
// P,Q   F(A) and F(B)     X,Y  sample point and value

Lbl 1
Menu("RIEMANN SUMS","LEFT",A,"RIGHT",B,"MIDPOINT",C,"TRAPEZOID",D,"ALL FOUR",E,"MAIN MENU",9,"QUIT",0)
Lbl A
1→T
Goto 2
Lbl B
2→T
Goto 2
Lbl C
3→T
Goto 2
Lbl D
4→T
Goto 2
Lbl E
5→T
Lbl 2
ClrHome
Disp "F MUST EXIST","FROM A TO B"
If sin(π)>.01
Disp "USE RADIAN MODE"
Input "F(X)=",Str0
Input "FROM A=",A
Input "TO B=",B
Input "STRIPS N=",N
ClrHome
If imag(A)≠0 or imag(B)≠0
Goto 6
If imag(N)≠0
Goto 7
If N<1 or N>100 or fPart(N)≠0
Goto 7
(B-A)/N→H
0→S
0→M
0→P
0→Q
Disp "WORKING"
// Only the points the chosen sum needs are used, so the others may be undefined.
For(K,(T=2)+.5(T=3),N-(T=1)-.5(T=3),1-.5(T=5))
  A+KH→X
  // Land exactly on B, because rounding error could step outside the domain.
  If K=N
  B→X
  expr(Str0)→Y
  If K=0
  Y→P
  If K=N
  Y→Q
  If fPart(K)=0
  S+Y→S
  If fPart(K)≠0
  M+Y→M
End
ClrHome
Disp "WIDTH=",H
If T=1 or T=5
Disp "LEFT SUM=",H(S-Q)
If T=2 or T=5
Disp "RIGHT SUM=",H(S-P)
If T=5
Pause
If T=5
ClrHome
If T=3 or T=5
Disp "MIDPOINT SUM=",HM
If T≥4
Disp "TRAPEZOID SUM=",H(S-(P+Q)/2)
Goto 8
Lbl 6
Disp "A AND B MUST BE","REAL NUMBERS"
Goto 8
Lbl 7
Disp "N MUST BE WHOLE,","1 TO 100"

Lbl 8
Pause
DelVar Str0
Menu("RIEMANN SUMS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
