// PrepMeCalc: Polynomial Solver (prgmPOLYROOT)
// Finds every real and complex root of a polynomial of degree 2 to 8, numerically.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N      degree                     G  how many roots are exactly 0
// ʟPMC   coefficients, highest power first, divided by the first one
// ʟPMR   root estimates             ʟPMD  corrections, then derivative coefficients
// ʟPMY   finished roots             ʟPMX  real roots, sorted
// ʟPMK   1,2,...,N                  ʟPMM  1 for each estimate in the same cluster
// W      root being finished        M  its multiplicity        E  cluster size limit
// A,C,D,I,J,K,P,Q,S,T are working values.

Lbl 1
ClrHome
Disp "POLYNOMIAL ROOTS","DEGREE 2 TO 8"
Input "DEGREE=",N
If imag(N)≠0
Goto 4
If fPart(N)≠0 or N<2 or N>8
Goto 4
N+1→dim(ʟPMC)
For(I,1,N+1)
  ClrHome
  Disp "COEFFICIENT OF","X^"+sub("0123456789",N+2-I,1)
  Input "COEF=",C
  // A complex entry is replaced by a flag, so the list stays real.
  If I=1
  0→T
  If imag(C)≠0
  Then
    1→T
    1→C
  End
  C→ʟPMC(I)
End
If T
Goto 5
If ʟPMC(1)=0
Goto 6
If max(abs(ʟPMC))/1ᴇ10>abs(ʟPMC(1))
Goto 7
ʟPMC/ʟPMC(1)→ʟPMC

// Each zero at the end is a root of exactly 0.
0→G
While ʟPMC(N+1)=0
  N-1→N
  G+1→G
End
N+1→dim(ʟPMC)
DelVar ʟPMX
G→dim(ʟPMX)
If N>0
Then
  ClrHome
  Disp "PLEASE WAIT"
  // Durand-Kerner: improve all the estimates together.
  seq(K,K,1,N)→ʟPMK
  abs(ʟPMC(N+1))^(1/N)*(.4+.9𝑖)^ʟPMK→ʟPMR
  0→J
  Repeat J=80 or max(abs(ʟPMD)-1ᴇ⁻11abs(ʟPMR))≤0
    J+1→J
    ʟPMR+ʟPMC(2)→ʟPMD
    For(I,3,N+1)
      ʟPMD*ʟPMR+ʟPMC(I)→ʟPMD
    End
    For(I,1,N)
      prod(ʟPMR(I)-ʟPMR+(ʟPMK=I))→D
      If abs(D)>0
      ʟPMD(I)/D→ʟPMD(I)
    End
    ʟPMR-ʟPMD→ʟPMR
  End

  // A root of multiplicity M shows up as M nearby estimates. It is a simple root of
  // derivative number M-1, where Newton's method is accurate.
  ʟPMR→ʟPMY
  For(I,1,N)
    .02→E
    Repeat T
      abs(ʟPMR-ʟPMR(I))≤E*abs(ʟPMR(I))→ʟPMM
      sum(ʟPMM)→M
      sum(ʟPMR*ʟPMM)/M→W
      ʟPMC→ʟPMD
      For(K,2,M)
        dim(ʟPMD)→D
        seq(ʟPMD(J)*(D-J),J,1,D-1)→ʟPMD
      End
      For(K,1,3)
        ʟPMD(1)→P
        0→Q
        For(J,2,dim(ʟPMD))
          QW+P→Q
          PW+ʟPMD(J)→P
        End
        If abs(Q)>0
        W-P/Q→W
      End
      // Keep it only if it really solves the equation; otherwise use a smaller cluster.
      1→P
      1→S
      For(J,2,N+1)
        PW+ʟPMC(J)→P
        S*abs(W)+abs(ʟPMC(J))→S
      End
      M=1 or abs(P)≤2ᴇ⁻13*S→T
      E/20→E
    End
    If abs(imag(W))≤1ᴇ⁻10*abs(W)
    real(W)→W
    If abs(real(W))≤1ᴇ⁻10*abs(W)
    imag(W)𝑖→W
    W→ʟPMY(I)
    If imag(W)=0
    real(W)→ʟPMX(1+dim(ʟPMX))
  End
End

ClrHome
dim(ʟPMX)→D
If D=0
Disp "NO REAL ROOTS"
If D>0
Then
  SortA(ʟPMX)
  Disp "REAL ROOTS"
  For(I,1,D)
    If I>1 and fPart((I-1)/3)=0
    Then
      Pause
      ClrHome
      Disp "MORE REAL ROOTS"
    End
    Disp "X=",ʟPMX(I)
  End
End
If N+G>D
Then
  For(I,1,N)
    ʟPMY(I)→W
    If imag(W)>0
    Then
      Pause
      ClrHome
      Disp "COMPLEX PAIR","X=",conj(W),"X=",W
    End
  End
End
Goto 8

Lbl 4
ClrHome
Disp "DEGREE MUST BE A","WHOLE NUMBER","FROM 2 TO 8"
Goto 8
Lbl 5
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl 6
ClrHome
Disp "THE FIRST","COEFFICIENT","CANNOT BE 0"
Goto 8
Lbl 7
ClrHome
Disp "NUMBERS ARE TOO","FAR APART IN","SIZE"

Lbl 8
Pause
DelVar ʟPMC
DelVar ʟPMD
DelVar ʟPMK
DelVar ʟPMM
DelVar ʟPMR
DelVar ʟPMX
DelVar ʟPMY
Menu("POLYNOMIAL ROOTS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
