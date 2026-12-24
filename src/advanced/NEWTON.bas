// PrepMeCalc: Newton's Method (prgmNEWTON)
// Improves a guess with X-F(X)/F'(X) until it settles on a root of F(X)=0.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Str0  F(X) as typed      A  current estimate     N  steps taken
// Y     F(A)               D  slope at A           H  distance used to measure the slope
// S     size of the last step    E  1 to stop, 2 if the slope is 0, 3 if A runs away
// ʟPM   every estimate, starting with the guess    X,P  sample point and value

Lbl 1
ClrHome
Disp "NEWTON'S METHOD","SOLVES F(X)=0","ERROR? TRY A","CLOSER GUESS"
If sin(π)>.01
Disp "USE RADIAN MODE"
Input "F(X)=",Str0
Input "GUESS X=",A
ClrHome
If imag(A)≠0 or abs(A)≥1ᴇ9
Goto 6
{A}→ʟPM
0→N
0→E
1→S
Repeat E or N=50
  A→X
  expr(Str0)→Y
  If Y=0
  Then
    1→E
    0→S
  Else
    .001→H
    If A≠0
    min(H,.001abs(A))→H
    max(H,1ᴇ⁻7)→H
    A+H→X
    expr(Str0)→P
    A-H→X
    (P-expr(Str0))/(2H)→D
    If D=0
    2→E
    If D≠0
    Then
      ⁻Y/D→S
      // A huge step could overflow the next F(X), so limit it.
      If abs(S)>5+abs(A)
      (5+abs(A))S/abs(S)→S
      A+S→A
      N+1→N
      A→ʟPM(N+1)
      abs(S)→S
      If S≤1ᴇ⁻11*abs(A) or S≤1ᴇ⁻13
      1→E
      If abs(A)≥1ᴇ9
      3→E
    End
  End
End
If E=2
Goto 4
If E=3 or S>1ᴇ⁻5*(1+abs(A))
Goto 5
// An answer this close to 0 is 0 unless F says otherwise.
If abs(A)<1ᴇ⁻12
0→A
A→X
Disp "ROOT IS ABOUT=",A,"F(ROOT)=",expr(Str0),"STEPS=",N
// Pause first, so that the root does not scroll away.
If S>1ᴇ⁻9*(1+abs(A))
Pause
If S>1ᴇ⁻9*(1+abs(A))
Disp "ONLY A FEW GOOD","DIGITS: REPEATED","ROOT"
Goto 7
Lbl 4
Disp "SLOPE IS 0 AT X=",A,"TRY ANOTHER","GUESS"
Goto 7
Lbl 5
Disp "NO ROOT FOUND.","TRY ANOTHER","GUESS"
Lbl 7
Pause
ClrHome
Disp "EVERY ESTIMATE="
Pause ʟPM
Goto 3
Lbl 6
Disp "USE A REAL GUESS","UNDER 1ᴇ9"
Pause
Lbl 3
DelVar ʟPM
DelVar Str0
Menu("NEWTON'S METHOD","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
