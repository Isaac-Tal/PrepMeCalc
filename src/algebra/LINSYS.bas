// PrepMeCalc: System of Equations (prgmLINSYS)
// Solves 2 equations in X,Y or 3 equations in X,Y,Z.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N      number of equations        ʟPM  every number entered, row by row
// [J]    3 by 4 working matrix. With 2 equations, the third row says Z=0.
// [I]    largest size each entry could have had, to spot rounding error
// G      determinant                R  next pivot row (rank+1 at the end)
// A,B,C,D  one equation as entered  X,Y,Z  solution
// H,I,J,K,P,Q,T are working values.

Lbl 1
Menu("LINEAR SYSTEMS","2 EQUATIONS",2,"3 EQUATIONS",3)
Lbl 2
2→N
Goto 4
Lbl 3
3→N
Lbl 4
DelVar ʟPM
0→dim(ʟPM)
0→H
For(I,1,N)
  ClrHome
  Disp "EQUATION "+sub("123",I,1)
  0→C
  If N=2
  Then
    Disp "AX+BY=C"
    Input "A=",A
    Input "B=",B
    Input "C=",D
  Else
    Disp "AX+BY+CZ=D"
    Input "A=",A
    Input "B=",B
    Input "C=",C
    Input "D=",D
  End
  max(H,max(abs(imag({A,B,C,D}))))→H
  For(J,1,4)
    real(A(J=1)+B(J=2)+C(J=3)+D(J=4))→ʟPM(4I+J-4)
  End
End
If H>0
Goto 6
If max(abs(ʟPM))>1ᴇ15 or max(ʟPM≠0 and abs(ʟPM)<1ᴇ⁻15)
Goto 7

{3,4}→dim([J])
Fill(0,[J])
1→[J](3,3)
For(I,1,N)
  For(J,1,4)
    ʟPM(4I+J-4)→[J](I,J)
  End
End
abs([J])→[I]

// Gauss-Jordan elimination with the largest available pivot.
1→G
1→R
For(C,1,3)
  R→P
  For(I,R,3)
    If abs([J](I,C))>abs([J](P,C))
    I→P
  End
  [J](P,C)→D
  GD→G
  If D≠0
  Then
    If P≠R
    ⁻G→G
    For(J,1,4)
      [J](P,J)/D→T
      [J](R,J)→[J](P,J)
      T→[J](R,J)
      [I](P,J)/abs(D)→T
      [I](R,J)→[I](P,J)
      T→[I](R,J)
    End
    For(I,1,3)
      [J](I,C)→K
      If I≠R and K≠0
      Then
        [I](I,C)→H
        For(J,C,4)
          [J](I,J)-K*[J](R,J)→Q
          max([I](I,J),H*[I](R,J))→[I](I,J)
          // A difference this small is only rounding error.
          If abs(Q)≤1ᴇ⁻12*[I](I,J)
          0→Q
          Q→[J](I,J)
        End
      End
    End
    R+1→R
  End
End
ClrHome
If R≤3
Goto 5

[J](1,4)→X
[J](2,4)→Y
[J](3,4)→Z
// Whole-number equations: every answer is a whole number over G.
max(abs(fPart(ʟPM)))=0 and abs(G)<9999.5→H
If H
Then
  round(G,0)→G
  max(abs({X,Y,Z}))<1ᴇ8→H
End
If H
Then
  round(XG,0)/G→X
  round(YG,0)/G→Y
  round(ZG,0)/G→Z
  max(abs(fPart({X,Y,Z})))>0→H
End
Disp "1 SOLUTION","X=",X,"Y=",Y
If N=3
Disp "Z=",Z
If H=0
Goto 8
Pause
ClrHome
Disp "EXACT SOLUTION","X=",X►Frac
Disp "Y=",Y►Frac
If N=3
Disp "Z=",Z►Frac
Goto 8

// Rows without a pivot say 0=number.
Lbl 5
0→K
For(I,R,3)
  If [J](I,4)≠0
  1→K
End
If K
Disp "NO SOLUTION"
If K=0
Disp "INFINITELY MANY","SOLUTIONS"
Goto 8

Lbl 6
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
DelVar [I]
DelVar [J]
Menu("LINEAR SYSTEMS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
