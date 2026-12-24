// PrepMeCalc: Polynomial Division (prgmPOLYDIV)
// Divides a polynomial by X-R (synthetic division) or by another polynomial.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N,M    degrees of the dividend and divisor
// ʟPMA   dividend, highest power first; becomes the quotient and then the remainder
// ʟPMB   divisor                    ʟPMS  largest size each entry had, to spot rounding error
// K      1 to divide by X-R, 2 to divide by a polynomial
// R      number in X-R              E  1 if a complex number was entered
// C,D,F,I,J,L,T are working values.

Lbl 1
Menu("POLY DIVISION","DIVIDE BY X-R",2,"BY POLYNOMIAL",3)
Lbl 2
1→K
Goto 4
Lbl 3
2→K
Lbl 4
ClrHome
0→E
1→M
1→R
Disp "POLY DIVISION","DEGREES 1 TO 8"
Input "TOP DEGREE=",N
If K=2
Input "BOTTOM DEG=",M
If max(abs(imag({N,M})))>0
Goto 5
If max(fPart({N,M})≠0) or min({N,M})<1 or max({N,M})>8
Goto 5
If M>N
Goto 6
N+1→dim(ʟPMA)
M+1→dim(ʟPMB)
For(J,1,K)
  If J=1
  N→L
  If J=2
  M→L
  For(I,0,L)
    ClrHome
    If J=1
    Disp "TOP, COEF OF"
    If J=2
    Disp "BOTTOM, COEF OF"
    Disp "X^"+sub("0123456789",L-I+1,1)
    Input "COEF=",C
    If imag(C)≠0
    Then
      1→E
      1→C
    End
    If J=1
    C→ʟPMA(I+1)
    If J=2
    C→ʟPMB(I+1)
  End
End
If K=1
Then
  ClrHome
  Disp "DIVIDE BY X-R"
  Input "R=",R
  If imag(R)≠0
  Then
    1→E
    1→R
  End
  {1,⁻R}→ʟPMB
End
If E
Goto 7
If ʟPMA(1)=0 or ʟPMB(1)=0
Goto A
If max(abs(ʟPMA))>1ᴇ10 or max(abs(ʟPMB))/1ᴇ6>abs(ʟPMB(1)) or abs(ʟPMB(1))<1ᴇ⁻10
Goto B

// Long division in place. With divisor X-R it is synthetic division.
abs(ʟPMA)→ʟPMS
N-M+1→D
For(I,1,D)
  ʟPMA(I)/ʟPMB(1)→F
  F→ʟPMA(I)
  For(J,1,M)
    F*ʟPMB(J+1)→T
    ʟPMA(I+J)-T→C
    max(ʟPMS(I+J),abs(T))→ʟPMS(I+J)
    If abs(C)≤1ᴇ⁻12*ʟPMS(I+J)
    0→C
    C→ʟPMA(I+J)
  End
End

// Show the quotient (J=1), then the remainder (J=2), three terms to a page.
For(J,1,2)
  D→L
  If J=2
  M→L
  If J=1 or K=2
  Then
    For(I,1,L)
      If fPart((I-1)/3)=0
      Then
        If J=2 or I>1
        Pause
        ClrHome
        If J=1
        Disp "QUOTIENT"
        If J=2
        Disp "REMAINDER"
      End
      If I<L
      Disp "COEF OF X^"+sub("0123456789",L-I+1,1)+"="
      If I=L
      Disp "CONSTANT="
      Disp ʟPMA(I+(J=2)*D)
    End
  End
End
If K=1
Then
  Pause
  ClrHome
  Disp "REMAINDER=",ʟPMA(N+1),"THIS IS P(R)"
End
If max(abs(seq(ʟPMA(I),I,D+1,N+1)))=0
Then
  If K=2
  Pause
  If K=2
  ClrHome
  Disp "DIVIDES EVENLY,","SO IT IS A","FACTOR"
End
Goto 8

Lbl 5
ClrHome
Disp "DEGREES MUST BE","WHOLE NUMBERS","FROM 1 TO 8"
Goto 8
Lbl 6
ClrHome
Disp "BOTTOM DEGREE IS","LARGER, SO THE","QUOTIENT IS 0","AND THE TOP IS","THE REMAINDER"
Goto 8
Lbl 7
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl A
ClrHome
Disp "THE FIRST","COEFFICIENT","CANNOT BE 0"
Goto 8
Lbl B
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPMA
DelVar ʟPMB
DelVar ʟPMS
Menu("POLY DIVISION","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
