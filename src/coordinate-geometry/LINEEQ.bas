// PrepMeCalc: Line Equation Solver (prgmLINEEQ)
// Line from two points, a point and a slope, or AX+BY=C.
// Shows slope and intercepts, then slope-intercept, point-slope and standard form.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// T    1 two points, 2 point and slope, 3 AX+BY=C
// A,B  a point on the line      C,D  second point
// P,Q,R  the line as PX+QY=R
// K,J  see the comment below
// ʟPMF, ʟPMG  tops and bottoms of the fractions in the equations; F,G is the current one
// Str7  equation being built      E,C,L,V,W,Str6  scratch
// ʟPM, ʟPMF, ʟPMG, Str6 and Str7 are temporary and deleted at the end.

Lbl 1
ClrHome
Menu("LINE EQUATION","2 POINTS",2,"POINT + SLOPE",3,"AX+BY=C",4)
Lbl 2
ClrHome
1→T
Disp "LINE THROUGH","(X1,Y1),(X2,Y2)"
Input "X1=",A
Input "Y1=",B
Input "X2=",C
Input "Y2=",D
{A,B,C,D}→ʟPM
Goto 5
Lbl 3
ClrHome
2→T
Disp "POINT AND SLOPE"
Input "X1=",A
Input "Y1=",B
Input "SLOPE=",P
{A,B,P}→ʟPM
Goto 5
Lbl 4
ClrHome
3→T
Disp "AX+BY=C"
Input "A=",P
Input "B=",Q
Input "C=",D
{P,Q,D}→ʟPM

Lbl 5
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
If T=1
Then
  D-B→P
  A-C→Q
End
If T=2
⁻1→Q
ClrHome
If P=0 and Q=0
Goto A
If T=3
Then
  // Use an intercept as the point.
  0→A
  0→B
  If Q=0
  D/P→A
  If Q≠0
  D/Q→B
End
If Q=0
Goto B
If P=0
Goto C

PA+QB→R
// A sum this small is only rounding error.
If abs(R)≤1ᴇ⁻12(abs(PA)+abs(QB))
0→R
Disp "Y=MX+B","M=",⁻P/Q,"B=",R/Q,"X-INTERCEPT=",R/P
Pause

{A,B,P,Q}→ʟPM
// Find the smallest K up to 100 that makes every number whole. J=1 if there is one.
0→K
Repeat J or K=100
  K+1→K
  max(abs(KʟPM-round(KʟPM,0))-1ᴇ⁻12abs(KʟPM))≤0 and max(abs(KʟPM))<1ᴇ5→J
End
ClrHome
If J=0
Disp "AX+BY=C","A=",P,"B=",Q,"C=",R
If J=0
Goto 8

// Whole numbers from here on: (PK)X+(QK)Y=R is the line.
round(KʟPM,0)→ʟPM
ʟPM(3)→P
ʟPM(4)→Q
PʟPM(1)+QʟPM(2)→R
gcd(abs(PK),abs(QK))→E
If R≠0
gcd(E,abs(R))→E
If P<0
⁻E→E
{⁻P,R,ʟPM(2),⁻P,ʟPM(1),PK/E,QK/E,R/E}→ʟPMF
{Q,QK,K,Q,K,1,1,1}→ʟPMG
" "→Str7
// Each step adds one number and the text before it.
For(I,1,8)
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
  I=2 or I=3 or I=5 or I=7→W
  I=1 or I=4 or I=6 or I=7→V
  If I≠6
  Str7+sub("Y=XY=(XXY=",expr(sub("13456189",I,1)),1+(I=1 or I=5 or I=8))→Str7
  // The point's coordinates are subtracted.
  If I=3 or I=5
  ⁻F→F
  If I=2 and F=0
  0→W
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
  If I=5 or (V and G≠1)
  Str7+")"→Str7
  If I=2
  Disp "SLOPE-INTERCEPT"
  If I=5
  Disp "POINT-SLOPE"
  If I=8
  Disp "STANDARD FORM"
  If I=2 or I=5 or I=8
  Then
    If length(Str7)>27
    " TOO LONG TO SHOW"→Str7
    Disp sub(Str7,2,length(Str7)-1)
    " "→Str7
  End
End
Goto 8

Lbl A
If T=1
Disp "SAME POINT TWICE","NO SINGLE LINE"
If T=3
Disp "NOT A LINE","A AND B ARE 0"
Goto 8
Lbl B
Disp "VERTICAL LINE","X=",A,"SLOPE UNDEFINED"
Goto 8
Lbl C
Disp "HORIZONTAL LINE","Y=",B,"SLOPE IS 0"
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
Menu("LINE EQUATION","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
