// PrepMeCalc: Limits (prgmLIMITS)
// Estimates a limit from the left, the right, both, or at infinity, without using F(A).
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Str0   F(X) as typed        A  the number X approaches
// T      tool: 1 both sides, 2 left, 3 right, 4 infinity, 5 negative infinity
// S      side: ⁻1 or 1        H  distance from A, or 1/abs(X) for infinity
// ʟPM    row of the extrapolation table
// M,V    result: 0 not clear, 1 the number V, 2 infinity, 3 negative infinity
// G,L    the same for the left side when T=1
// Y,Q    samples              U,D,C  changes between samples, newest first
// I,J    counts of shrinking and growing changes    K,P  counter, previous estimate

Lbl 1
Menu("LIMITS","X TO A NUMBER",A,"LEFT SIDE",B,"RIGHT SIDE",C,"X TO INFINITY",D,"X TO ⁻INFINITY",E,"MAIN MENU",9,"QUIT",0)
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
Disp "LIMITS","F MUST EXIST","CLOSE TO THERE"
If sin(π)>.01
Disp "USE RADIAN MODE"
Input "F(X)=",Str0
0→A
If T<4
Input "X GOES TO=",A
If imag(A)≠0 or abs(A)≥1ᴇ9
Goto 6
ClrHome
0→M
0→V
For(S,1-2(T≤2 or T=5),1-2(T=2 or T=5),2)
  M→G
  V→L
  0→M
  0→V
  0→K
  0→P
  {0}→ʟPM
  // An uneven start avoids landing on simple numbers where F may not exist.
  .097max(1,abs(A)/1000)→H
  // First, extrapolate six samples to H=0. This is accurate for smooth functions.
  Repeat K=6 or M
    A+HS→X
    If T>3
    S/H→X
    expr(Str0)→Y
    // Stop early, before something like 𝑒^(1/X) overflows.
    If abs(Y)≥1ᴇ20
    2+(Y<0)→M
    V→P
    Y→V
    For(J,1,K)
      ʟPM(J)→U
      V→ʟPM(J)
      V+(V-U)/(2^J-1)→V
    End
    V→ʟPM(K+1)
    K+1→K
    H/2→H
  End
  If M=0 and abs(V-P)≤1ᴇ⁻6*(1+abs(V))
  Then
    1→M
    round(V,7)→V
  End
  // Otherwise go much closer and watch whether the changes shrink or grow.
  If M=0
  Then
    // Back to the last distance used, so that every change below is one factor of 10.
    2H→H
    0→I
    0→J
    0→D
    0→K
    Repeat K=6 or M
      Y→Q
      D→C
      H/10→H
      A+HS→X
      If T>3
      S/H→X
      expr(Str0)→Y
      Y-Q→D
      If K>0 and abs(D)<.5abs(C)
      I+1→I
      If K>0 and CD>0 and abs(D)≥.9abs(C)
      J+1→J
      If abs(Y)≥1ᴇ20
      2+(Y<0)→M
      K+1→K
    End
    If M=0 and abs(D)≤1ᴇ⁻7*(1+abs(Y))
    Then
      1→M
      round(Y,6)→V
    End
    If M=0 and J=5
    2+(D<0)→M
    If M=0 and I≥4
    Then
      1→M
      round(Y-D²/(D-C),6)→V
    End
  End
  "NOT CLEAR"→Str9
  If M=2
  "INFINITY"→Str9
  If M=3
  "⁻INFINITY"→Str9
  If T>1
  Disp "LIMIT IS ABOUT="
  If T=1 and S<0
  Disp "FROM THE LEFT="
  If T=1 and S>0
  Disp "FROM THE RIGHT="
  If M=1
  Disp V
  If M≠1
  Disp Str9
End
If T>1
Goto 8
If M=0 or G=0
Goto 5
If M≠G
Goto 4
If M=1 and abs(V-L)>1ᴇ⁻5*(1+abs(V))
Goto 4
Disp "LIMIT IS ABOUT="
If M=1
Disp V
If M≠1
Disp Str9
Goto 8
Lbl 4
Disp "SIDES DIFFER:","NO LIMIT"
Goto 8
Lbl 5
Disp "NO CLEAR LIMIT"
Goto 8
Lbl 6
ClrHome
Disp "USE A REAL","NUMBER UNDER 1ᴇ9"

Lbl 8
Pause
DelVar ʟPM
DelVar Str9
DelVar Str0
Menu("LIMITS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
