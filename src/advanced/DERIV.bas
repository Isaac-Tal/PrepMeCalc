// PrepMeCalc: Numerical Derivatives (prgmDERIV)
// Estimates F'(A) and warns about corners, jumps and vertical tangents.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Str0  F(X) as typed       A  where to find the slope
// Y     F(A)                H  distance to the sample points, halved twice
// ʟPM   slopes through A-H and A+H for each H
// ʟPMS  right slope minus left slope for each H
// D     derivative          S  right slope minus left slope as H goes to 0
// T     size a warning sign must have to be more than rounding error
// P,Q   samples, then other temporary values

Lbl 1
ClrHome
Disp "DERIVATIVES","F MUST EXIST ON","BOTH SIDES OF X"
If sin(π)>.01
Disp "USE RADIAN MODE"
Input "F(X)=",Str0
Input "AT X=",A
If imag(A)≠0
Goto 6
If abs(A)≥1ᴇ9
Goto 7
.01→H
// Stay on the same side of 0 as A, where functions such as ln(X) exist.
If A≠0
min(H,abs(A)/20)→H
If A≠0
max(H,1ᴇ⁻7*abs(A))→H
A→X
expr(Str0)→Y
{0,0,0}→ʟPM
ʟPM→ʟPMS
For(I,1,3)
  A+H→X
  expr(Str0)→P
  A-H→X
  expr(Str0)→Q
  (P-Q)/(2H)→ʟPM(I)
  (P-2Y+Q)/H→ʟPMS(I)
  H/2→H
End
// Richardson extrapolation cancels the H² and H^4 error terms.
(64ʟPM(3)-20ʟPM(2)+ʟPM(1))/45→D
// If the error halves instead of quartering, F bends suddenly at A. Cancel the H and H² terms.
If abs(ʟPM(3)-ʟPM(2))>.35abs(ʟPM(2)-ʟPM(1))
(8ʟPM(3)-6ʟPM(2)+ʟPM(1))/3→D
1ᴇ⁻6*(1+abs(D))+1ᴇ⁻11*abs(Y)/H→T
ClrHome
Disp "F(X)=",Y
// For a smooth curve both of these shrink steadily as H is halved.
If abs(ʟPMS(3))>max(T,1.2abs(ʟPMS(1)))
Goto 5
If abs(ʟPMS(3))>max(T,.8abs(ʟPMS(1)))
Goto 4
If abs(ʟPM(3)-ʟPM(2))>max(T,.8abs(ʟPM(2)-ʟPM(1)))
Goto 5
If abs(D)≤1ᴇ⁻13*(abs(Y)/H+abs(ʟPM(1)))
0→D
// About 8 digits are reliable.
If D≠0
Then
  10^(int(log(abs(D))))→P
  Pround(D/P,7)→D
End
Disp "F'(X) IS ABOUT=",D
If D>0
Disp "INCREASING"
If D<0
Disp "DECREASING"
If D=0
Disp "FLAT HERE"
Goto 8

Lbl 4
(8ʟPMS(3)-6ʟPMS(2)+ʟPMS(1))/3→S
Disp "CORNER, NO SLOPE","LEFT SLOPE=",round(D-S/2,6),"RIGHT SLOPE=",round(D+S/2,6)
Goto 8
Lbl 5
Disp "NO DERIVATIVE","FOUND: JUMP,","CUSP OR VERTICAL"
Goto 8
Lbl 6
ClrHome
Disp "X MUST BE REAL"
Goto 8
Lbl 7
ClrHome
Disp "X IS TOO LARGE"

Lbl 8
Pause
DelVar ʟPM
DelVar ʟPMS
DelVar Str0
Menu("DERIVATIVES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
