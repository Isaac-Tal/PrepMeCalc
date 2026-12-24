// PrepMeCalc: Quadratic Solver (prgmQUAD)
// Solves AX²+BX+C=0. Shows decimal roots, exact roots, discriminant, vertex and axis.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,C  coefficients as entered
// P,Q,R  the same equation scaled to small whole numbers when possible
// J      1 if P,Q,R are whole numbers small enough for exact arithmetic
// D      discriminant of P,Q,R      M  discriminant of A,B,C
// X,Y    roots                      H,K  vertex
// S,N    abs(D)=S²N with N square-free (exact form)
// ʟPM, Str6 to Str9 are temporary and deleted at the end.

Lbl 1
ClrHome
Disp "QUADRATIC SOLVER","AX²+BX+C=0"
Input "A=",A
Input "B=",B
Input "C=",C
{A,B,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If A=0
Goto 4
// Outside this range, B²/A could overflow.
If max(abs(ʟPM))≥1ᴇ25 or abs(A)≤1ᴇ⁻25
Goto 7

// Up to 3 decimal places can be scaled to whole numbers without changing the roots.
If max(abs(fPart(ʟPM)))>0
1000ʟPM→ʟPM
max(abs(fPart(ʟPM)))=0 and max(abs(ʟPM))<1ᴇ13→J
If J=0
{A,B,C}→ʟPM
ʟPM(1)→P
ʟPM(2)→Q
ʟPM(3)→R
If J and max(abs(ʟPM))<1ᴇ12
Then
  // gcd( rejects 0 and numbers from 1ᴇ12 up.
  abs(P)→G
  If Q≠0
  gcd(G,abs(Q))→G
  If R≠0
  gcd(G,abs(R))→G
  P/G→P
  Q/G→Q
  R/G→R
End
If Q²≥1ᴇ13 or abs(4PR)≥1ᴇ13
0→J

Q²-4PR→D
B²-4AC→M
// Without whole numbers, a difference this small is only rounding error.
If J=0 and abs(D)≤1ᴇ⁻12*(Q²+abs(4PR))
0→D
If D=0
0→M
⁻B/(2A)→H
⁻M/(4A)→K

ClrHome
If D>0
Then
  // Adding numbers of the same sign first avoids losing digits; R/T gives the other root.
  ⁻(Q+√(D))/2→T
  If Q<0
  (√(D)-Q)/2→T
  min(T/P,R/T)→X
  max(T/P,R/T)→Y
  Disp "2 REAL ROOTS","X1=",X,"X2=",Y
End
If D=0
Then
  H→X
  H→Y
  Disp "1 REAL ROOT","(DOUBLE ROOT)","X=",X
End
If D<0
Then
  √(⁻D)/(2abs(P))→Y
  Disp "2 COMPLEX ROOTS","X1=",H-Y𝑖,"X2=",H+Y𝑖
End
Disp "DISCRIMINANT=",M
Pause

// Exact form: skipped for whole-number roots, inexact input, or a discriminant too big to factor quickly.
If J=0 or abs(D)≥1ᴇ8 or abs(P)≥1ᴇ11
Goto 3
If D≥0
Then
  0→J
  If fPart(X)≠0 or fPart(Y)≠0
  1→J
End
If J=0
Goto 3

// Pull square factors out of abs(D). Trial division only needs to reach the cube root.
1→S
abs(D)→N
round(√(N),0)→T
If T²-N=0
Then
  T→S
  1→N
Else
  N→L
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
    I+1+(I>2)→I
  End
  // What is left is 1, a prime, a prime squared, or two different primes.
  round(√(L),0)→T
  If T²-L=0
  Then
    ST→S
  Else
    NL→N
  End
End

ClrHome
Disp "EXACT ROOTS"
If D≥0 and N=1
Then
  Disp "X1=",X►Frac
  If D>0
  Disp "X2=",Y►Frac
  Pause
End
If D≥0 and N=1
Goto 3

// Roots are (⁻Q±S√(N))/(2P), reduced by G. ʟPM holds the four whole numbers to print.
gcd(S,2abs(P))→G
If Q≠0
gcd(G,abs(Q))→G
{abs(Q)/G,S/G,N,2abs(P)/G}→ʟPM
For(I,1,4)
  // Whole number to string, one digit at a time (toString( needs a newer CE).
  ʟPM(I)→L
  " "→Str6
  Repeat L=0
    sub("0123456789",round(10fPart(L/10),0)+1,1)+Str6→Str6
    int(L/10)→L
  End
  sub(Str6,1,length(Str6)-1)→Str6
  If I=1
  Str6→Str7
  If I=2
  Str6→Str8
  If I=3
  Str6→Str9
End
// Str8 becomes the part after the plus or minus sign.
If D<0
Then
  If ʟPM(2)=1
  "𝑖"→Str8
  If ʟPM(2)≠1
  Str8+"𝑖"→Str8
End
If N≠1
Then
  If D>0 and ʟPM(2)=1
  "√("+Str9+")"→Str8
  If D<0 or ʟPM(2)≠1
  Str8+"√("+Str9+")"→Str8
End
// Str6 becomes the ending. It already holds the denominator.
"/"+Str6→Str6
If Q≠0
")"+Str6→Str6
If ʟPM(4)=1
" "→Str6
Str8+Str6→Str8
// Str7 becomes the start.
If QP>0
"⁻"+Str7→Str7
If ʟPM(4)≠1
"("+Str7→Str7
If Q=0
Then
  Disp "X1=","⁻"+Str8,"X2=",Str8
Else
  Disp "X1=",Str7+"-"+Str8,"X2=",Str7+"+"+Str8
End
Pause

Lbl 3
ClrHome
Disp "VERTEX X=",H,"VERTEX Y=",K,"AXIS X=",H
If A>0
Disp "OPENS UP"
If A<0
Disp "OPENS DOWN"
Goto 8

// A=0: not a quadratic
Lbl 4
ClrHome
If B=0
Goto 5
Disp "A=0, SO THIS IS","LINEAR: BX+C=0","X=",⁻C/B
Goto 8
Lbl 5
Disp "A=0 AND B=0"
If C=0
Disp "INFINITELY MANY","SOLUTIONS"
If C≠0
Disp "NO SOLUTION"
Goto 8

Lbl 6
ClrHome
Disp "USE REAL NUMBERS","FOR A, B AND C"
Goto 8
Lbl 7
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
DelVar Str6
DelVar Str7
DelVar Str8
DelVar Str9
Menu("QUADRATIC SOLVER","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
