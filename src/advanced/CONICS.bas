// PrepMeCalc: Conic Sections (prgmCONICS)
// Center, vertices, foci, eccentricity, asymptotes or directrix from standard or general form.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// H,K    center or vertex
// P,Q    numbers under (X-H)² and (Y-K)² when the right side is 1; a negative one means minus
// A,C,D,E,F  general form AX²+CY²+DX+EY+F=0
// W      1 if the main axis is horizontal
// U,V,T  A², B² and C² of the ellipse or hyperbola
// N      parabola: Y-K=N(X-H)², or X-H=N(Y-K)² when W=1
// L,I    distance to vertex or focus, loop counter     G  temporary

Lbl 1
Menu("CONIC SECTIONS","CIRCLE",A,"ELLIPSE",B,"HYPERBOLA",C,"PARABOLA",D,"GENERAL FORM",E,"MAIN MENU",9,"QUIT",0)
Lbl A
ClrHome
Disp "(X-H)²+(Y-K)²=R²"
Input "H=",H
Input "K=",K
Input "RADIUS=",P
{H,K,P,1}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If P≤0
Goto 5
P²→P
P→Q
Goto 2
Lbl B
ClrHome
Disp "(X-H)²/P","+(Y-K)²/Q=1"
Goto F
Lbl C
ClrHome
Disp "(X-H)²/P","+(Y-K)²/Q=1","MAKE P OR Q < 0","FOR THE - TERM"
Lbl F
Input "H=",H
Input "K=",K
Input "P=",P
ClrHome
Input "Q=",Q
{H,K,P,Q}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If PQ=0
Goto 5
Goto 2

Lbl D
Menu("PARABOLA OPENS","UP OR DOWN",G,"LEFT OR RIGHT",H)
Lbl G
0→W
ClrHome
Disp "Y=A(X-H)²+K"
Goto I
Lbl H
1→W
ClrHome
Disp "X=A(Y-K)²+H"
Lbl I
Input "A=",N
Input "H=",H
Input "K=",K
{N,H,K,1}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If N=0
Goto 5
Goto 3

Lbl E
ClrHome
Disp "AX²+CY²+DX+EY+F","=0"
Input "A=",A
Input "C=",C
Input "D=",D
Input "E=",E
Input "F=",F
{A,C,D,E,F}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If max(abs(ʟPM))≥1ᴇ8 or sum(ʟPM≠0 and abs(ʟPM)<1ᴇ⁻8)
Goto 7
If A=0 and C=0
Goto 5
If AC=0
Goto 4
// Complete both squares: A(X-H)²+C(Y-K)²=G.
⁻D/(2A)→H
⁻E/(2C)→K
AH²+CK²-F→G
If abs(G)≤1ᴇ⁻12*(abs(A)H²+abs(C)K²+abs(F))
0→G
G/A→P
G/C→Q
ClrHome
If G=0 and AC>0
Disp "ONE POINT ONLY"
If G=0 and AC<0
Disp "TWO LINES THAT","CROSS AT"
If G=0
Disp "X=",H,"Y=",K
If G=0
Goto 8
Goto 2

// Only one squared term: a parabola, or lines.
Lbl 4
C≠0→W
ClrHome
// Swap the letters so that A and D go with the squared variable.
If W
Then
  C→A
  D→G
  E→D
  G→E
End
⁻D/(2A)→H
AH²-F→G
If abs(G)≤1ᴇ⁻12*(abs(A)H²+abs(F))
0→G
If E=0
Goto J
G/E→K
⁻A/E→N
If W
Then
  H→G
  K→H
  G→K
End
Goto 3
Lbl J
If G/A<0
Goto K
If G=0
Disp "ONE LINE"
If G≠0
Disp "PARALLEL LINES"
√(G/A)→L
If W=0
Disp "X=",H-L
If W=1
Disp "Y=",H-L
If G≠0
Disp "AND",H+L
Goto 8
Lbl K
ClrHome
Disp "NO REAL POINTS"
Goto 8

// Circle, ellipse or hyperbola
Lbl 2
If max(abs({H,K,P,Q}))≥1ᴇ20 or min(abs({P,Q}))<1ᴇ⁻20
Goto 7
If P<0 and Q<0
Goto K
ClrHome
If P=Q
Goto L
P>Q→W
max(P,Q)→U
min(P,Q)→V
U-V→T
If V>0
Disp "ELLIPSE"
If V<0
Disp "HYPERBOLA"
Disp "CENTER X=",H,"CENTER Y=",K,"ECCENTRICITY=",√(T/U)
Pause
ClrHome
Disp "A=",√(U),"B=",√(abs(V)),"C=",√(T)
Pause
ClrHome
If max(fPart(√(abs({U,V,T}))))>0
Then
  Disp "EXACT SQUARES"
  Disp "A²=",U►Frac
  Disp "B²=",abs(V)►Frac
  Disp "C²=",T►Frac
  Pause
End
√(U)→L
For(I,1,2)
  ClrHome
  If I=1
  Disp "VERTICES"
  If I=2
  Disp "FOCI"
  If W
  Disp "X=",H-L,"AND X=",H+L,"Y=",K
  If W=0
  Disp "Y=",K-L,"AND Y=",K+L,"X=",H
  Pause
  √(T)→L
End
ClrHome
If V>0
Disp "AREA=",π√(U)√(V)
If V<0
Disp "ASYMPTOTES CROSS","AT THE CENTER","SLOPE=",√(⁻Q/P),"AND SLOPE=",⁻√(⁻Q/P)
Goto 8
Lbl L
Disp "CIRCLE","CENTER X=",H,"CENTER Y=",K,"RADIUS=",√(P)
Pause
ClrHome
If fPart(√(P))≠0
Disp "EXACT RADIUS²=",P►Frac
Disp "AREA=",πP,"CIRCUMFERENCE=",2π√(P)
Goto 8

// Parabola. G is the signed distance from vertex to focus.
Lbl 3
If max(abs({N,H,K}))≥1ᴇ20 or abs(N)<1ᴇ⁻20
Goto 7
1/(4N)→G
ClrHome
Disp "PARABOLA","VERTEX X=",H,"VERTEX Y=",K
If W=0 and N>0
Disp "OPENS UP"
If W=0 and N<0
Disp "OPENS DOWN"
If W=1 and N>0
Disp "OPENS RIGHT"
If W=1 and N<0
Disp "OPENS LEFT"
Pause
ClrHome
Disp "FOCUS X=",H+GW,"FOCUS Y=",K+G(1-W)
Pause
ClrHome
If W=0
Disp "DIRECTRIX Y=",K-G,"AXIS X=",H
If W=1
Disp "DIRECTRIX X=",H-G,"AXIS Y=",K
Disp "LATUS RECTUM=",abs(4G)
Goto 8

Lbl 5
ClrHome
Disp "NOT A CONIC:","RADIUS MUST BE","OVER 0, SQUARED","TERMS NOT 0"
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
Menu("CONIC SECTIONS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
