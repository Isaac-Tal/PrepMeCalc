// PrepMeCalc: Distance Calculator (prgmDISTANCE)
// Distance between (X1,Y1) and (X2,Y2), as a decimal and in simplest radical form.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,C,D  the points (A,B) and (C,D)
// E  distance squared
// K,J  see the comment below
// S,N  the distance is S√(N)/K with N square-free (exact form)
// ʟPM, Str6 and Str7 are temporary and deleted at the end.

Lbl 1
ClrHome
Disp "DISTANCE","(X1,Y1),(X2,Y2)"
Input "X1=",A
Input "Y1=",B
Input "X2=",C
Input "Y2=",D
{A,B,C,D}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
(C-A)²+(D-B)²→E
ClrHome
Disp "DISTANCE=",√(E),"DISTANCE²=",E
If E=0
Disp "SAME POINT"
If E=0
Goto 8

// Find the smallest K up to 100 that makes every number whole. J=1 if there is one.
0→K
Repeat J or K=100
  K+1→K
  max(abs(KʟPM-round(KʟPM,0))-1ᴇ⁻12abs(KʟPM))≤0 and max(abs(KʟPM))<1ᴇ5→J
End
If J=0
Goto 8
round(KʟPM,0)→ʟPM
(ʟPM(3)-ʟPM(1))²+(ʟPM(4)-ʟPM(2))²→L
// Factoring anything bigger would take too long.
If L≥1ᴇ8
Goto 8

// Pull square factors out of L. Trial division only needs to reach the cube root.
1→S
1→N
round(√(L),0)→T
If T²-L=0
Then
  T→S
  1→L
End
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
gcd(S,K)→G
S/G→S
K/G→K
If N=1 and K=1
Goto 8
Pause
ClrHome
Disp "EXACT DISTANCE="
If N=1
Disp S/K►Frac
If N=1
Goto 8

// Text S√(N)/K, one whole number at a time (toString( needs a newer CE).
" "→Str7
{S,N,K}→ʟPM
For(I,1,3)
  ʟPM(I)→L
  If I=2
  Str7+"√("→Str7
  If I=3 and K≠1
  Str7+"/"→Str7
  If I=2 or L≠1
  Then
    " "→Str6
    Repeat L=0
      sub("0123456789",round(10fPart(L/10),0)+1,1)+Str6→Str6
      int(L/10)→L
    End
    Str7+sub(Str6,1,length(Str6)-1)→Str7
  End
  If I=2
  Str7+")"→Str7
End
Disp sub(Str7,2,length(Str7)-1)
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
DelVar Str6
DelVar Str7
Menu("DISTANCE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
