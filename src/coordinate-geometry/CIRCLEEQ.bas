// PrepMeCalc: Circle Equation Solver (prgmCIRCLEEQ)
// Center, radius and equations of a circle from its general form, its center
// and radius, its center and a point, or the ends of a diameter.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// H,K  center      N  radius squared
// A,B,C,D  numbers typed for the points or the equation
// S,J  smallest multiplier that makes everything whole, and whether there is one
// ʟPMF, F,G, L, C, E, Str6  scratch      Str7  equation being built
// ʟPM, ʟPMF, Str6 and Str7 are temporary and deleted at the end.

Lbl 1
ClrHome
Menu("CIRCLE EQUATION","GENERAL FORM",2,"CENTER+RADIUS",3,"CENTER+POINT",4,"DIAMETER ENDS",5)
Lbl 2
ClrHome
Disp "AX²+AY²+DX+EY","+F=0"
Input "A=",A
Input "D=",B
Input "E=",C
Input "F=",D
{A,B,C,D}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
If A=0
Goto A
⁻B/(2A)→H
⁻C/(2A)→K
H²+K²→N
D/A→E
N-E→N
// A difference this small is only rounding error.
If abs(N)≤1ᴇ⁻12abs(E)
0→N
Goto B
Lbl 3
ClrHome
Disp "(X-H)²+(Y-K)²=R²"
Input "H=",H
Input "K=",K
Input "RADIUS=",R
{H,K,R}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
If R≤0
Goto C
RR→N
Goto B
Lbl 4
ClrHome
Disp "CENTER (H,K)","POINT (X,Y)"
Input "H=",H
Input "K=",K
Input "X=",A
Input "Y=",B
{H,K,A,B}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
(A-H)²+(B-K)²→N
Goto B
Lbl 5
ClrHome
Disp "DIAMETER ENDS","(X1,Y1),(X2,Y2)"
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
(A+C)/2→H
(B+D)/2→K
((A-C)²+(B-D)²)/4→N

Lbl B
ClrHome
If N<0
Disp "NO REAL CIRCLE","RADIUS²=",N
If N=0
Disp "RADIUS IS 0","SINGLE POINT","X=",H,"Y=",K
If N≤0
Goto 8
Disp "CENTER X=",H,"CENTER Y=",K,"RADIUS=",√(N)
Pause
ClrHome
Disp "RADIUS²=",N

// Find the smallest S up to 100 that makes every number whole. J=1 if there is one.
{H,K,N}→ʟPM
0→S
Repeat J or S=100
  S+1→S
  max(abs(SʟPM-round(SʟPM,0))-1ᴇ⁻12abs(SʟPM))≤0 and max(abs(SʟPM))<1ᴇ9→J
End
If J=0
Goto D
round(SʟPM,0)→ʟPMF
" "→Str7
For(I,1,3)
  ʟPMF(I)→F
  S→G
  If F≠0
  gcd(abs(F),S)→G
  F/G→F
  S/G→G
  // H=0 or K=0 leaves just X² or Y².
  If I<3
  Then
    If F≠0
    Str7+"("→Str7
    Str7+sub("XY",I,1)→Str7
    If F≠0
    Str7+sub("+-",1+(F>0),1)→Str7
  End
  If F≠0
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
  If I<3
  Then
    If F≠0
    Str7+")"→Str7
    Str7+"²"+sub("+=",I,1)→Str7
  End
End
If length(Str7)≤27
Disp "STANDARD FORM",sub(Str7,2,length(Str7)-1)

Lbl D
Pause
ClrHome
H²+K²-N→F
// A difference this small is only rounding error.
If abs(F)≤1ᴇ⁻12(H²+K²+N)
0→F
Disp "X²+Y²+DX+EY+F=0","D=",⁻2H,"E=",⁻2K,"F=",F
Goto 8

Lbl A
ClrHome
Disp "NOT A CIRCLE","A CAN'T BE 0"
Goto 8
Lbl C
ClrHome
Disp "RADIUS MUST BE","MORE THAN 0"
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
DelVar Str6
DelVar Str7
Menu("CIRCLE EQUATION","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
