// PrepMeCalc: Parallel & Perpendicular Lines (prgmPARAPERP)
// Lines through a point, parallel and perpendicular to a given line.
// Shows each slope, Y-intercept, slope-intercept form and standard form.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B  the point
// P,Q,R  the new line as PX+QY=R
// T    1 parallel, 2 perpendicular      K,J  see the comment below
// ʟPMF, ʟPMG  tops and bottoms of the fractions in the equations; F,G is the current one
// Str7  equation being built      C,D,E,F,L,V,W,Str6  scratch
// ʟPM, ʟPMF, ʟPMG, Str6 and Str7 are temporary and deleted at the end.

Lbl 1
ClrHome
Menu("GIVEN LINE","KNOWN SLOPE",2,"2 POINTS",3,"AX+BY=C",4)
Lbl 2
ClrHome
Disp "GIVEN LINE"
Input "SLOPE=",P
⁻1→Q
{P,Q}→ʟPM
Goto 5
Lbl 3
ClrHome
Disp "GIVEN LINE","(X1,Y1),(X2,Y2)"
Input "X1=",C
Input "Y1=",D
Input "X2=",E
Input "Y2=",F
F-D→P
C-E→Q
{C,D,E,F}→ʟPM
Goto 5
Lbl 4
ClrHome
Disp "AX+BY=C","C DOESN'T MATTER"
Input "A=",P
Input "B=",Q
{P,Q}→ʟPM

Lbl 5
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
ClrHome
If P=0 and Q=0
Goto A
Disp "NEW LINE THROUGH"
Input "POINT X=",A
Input "POINT Y=",B
{A,B}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
{A,B,P,Q}→ʟPM
// Find the smallest K up to 100 that makes every number whole. J=1 if there is one.
0→K
Repeat J or K=100
  K+1→K
  max(abs(KʟPM-round(KʟPM,0))-1ᴇ⁻12abs(KʟPM))≤0 and max(abs(KʟPM))<1ᴇ5→J
End
If J
round(KʟPM,0)→ʟPM
1→T

Lbl B
PA+QB→R
// A sum this small is only rounding error.
If abs(R)≤1ᴇ⁻12(abs(PA)+abs(QB))
0→R
ClrHome
If T=1
Disp "PARALLEL"
If T=2
Disp "PERPENDICULAR"
If Q=0
Disp "SLOPE UNDEFINED","VERTICAL LINE","X=",A
If Q=0
Goto C
Disp "SLOPE=",⁻P/Q,"Y-INTERCEPT=",R/Q
If P=0
Disp "HORIZONTAL LINE"
If P=0 or J=0
Goto C

// Whole numbers C and D: the line is (CK)X+(DK)Y=F.
ʟPM(3)→C
ʟPM(4)→D
CʟPM(1)+DʟPM(2)→F
gcd(abs(CK),abs(DK))→E
If F≠0
gcd(E,abs(F))→E
If C<0
⁻E→E
{⁻C,F,CK/E,DK/E,F/E}→ʟPMF
{D,DK,1,1,1}→ʟPMG
" "→Str7
// Each step adds one number and the text before it.
For(I,1,5)
  ʟPMF(I)→F
  ʟPMG(I)→G
  // Reduce the fraction F/G and keep G positive.
  abs(G)→E
  If F≠0
  gcd(abs(F),E)→E
  If G<0
  ⁻E→E
  F/E→F
  G/E→G
  // W: joined with + or -      V: multiplies X or Y, so 1 is left out
  (I=2 and F≠0) or I=4→W
  I=1 or I=3 or I=4→V
  If I=1 or I=5
  Str7+"Y="→Str7
  If I=2 or I=4
  Str7+"X"→Str7
  If W
  Str7+sub("-+",1+(F>0),1)→Str7
  If W=0 and F<0
  Str7+"⁻"→Str7
  If V and G≠1
  Str7+"("→Str7
  If (V=0 or G≠1 or abs(F)≠1) and (I≠2 or F≠0)
  Then
    For(C,1,1+(G≠1))
      abs(F)→L
      If C=2
      Then
        G→L
        Str7+"/"→Str7
      End
      " "→Str6
      Repeat L=0
        sub("0123456789",round(10fPart(L/10),0)+1,1)+Str6→Str6
        int(L/10)→L
      End
      Str7+sub(Str6,1,length(Str6)-1)→Str7
    End
  End
  If V and G≠1
  Str7+")"→Str7
  If I=2 or I=5
  Then
    If length(Str7)>27
    " TOO LONG TO SHOW"→Str7
    Disp sub(Str7,2,length(Str7)-1)
    " "→Str7
  End
End

Lbl C
If T=2
Goto 8
Pause
// Turn the line by 90 degrees and go around once more.
2→T
P→E
⁻Q→P
E→Q
{ʟPM(1),ʟPM(2),⁻ʟPM(4),ʟPM(3)}→ʟPM
Goto B

Lbl A
Disp "THIS IS NOT A","LINE"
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
DelVar ʟPMF
DelVar ʟPMG
DelVar Str6
DelVar Str7
Menu("PARALLEL/PERP","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
