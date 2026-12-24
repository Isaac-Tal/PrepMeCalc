// PrepMeCalc: Fraction Toolkit (prgmFRACTION)
// Simplifies, adds, subtracts, multiplies and divides fractions, and turns decimals into fractions.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A/B, C/D  fractions as entered    K  operation: 1 + 2 - 3 * 4 /
// N/P       answer, reduced, P>0    X  decimal as entered
// F,G,H,I,L,Q,R,T are working values.
// ʟPM and Str6 to Str9 are temporary and deleted at the end.

Lbl 1
ClrHome
Menu("FRACTIONS","SIMPLIFY",2,"ADD",3,"SUBTRACT",4,"MULTIPLY",5,"DIVIDE",6,"DECIMAL→FRAC",7)
Lbl 2
Disp "SIMPLIFY A/B"
Input "A=",N
Input "B=",P
If max(abs(imag({N,P})))>0
Goto A
If max(abs(fPart({N,P})))>0
Goto A
Goto F

Lbl 3
1→K
Goto E
Lbl 4
2→K
Goto E
Lbl 5
3→K
Goto E
Lbl 6
4→K
Lbl E
Disp "A/B "+sub("+-*/",K,1)+" C/D"
Input "A=",A
Input "B=",B
Input "C=",C
Input "D=",D
If max(abs(imag({A,B,C,D})))>0
Goto A
If max(abs(fPart({A,B,C,D})))>0
Goto A
If BD=0
Goto C
If K=4 and C=0
Goto D
If max(abs({A,B,C,D}))≥1ᴇ6
Goto B
BD→P
If K=1
AD+BC→N
If K=2
AD-BC→N
If K=3
AC→N
If K=4
Then
  AD→N
  BC→P
End
Goto F

// Decimal: multiply by 10 until whole. If that fails, use continued fractions.
Lbl 7
Disp "DECIMAL TO","FRACTION"
Input "DECIMAL=",X
If imag(X)≠0
Goto A
If abs(X)≥1ᴇ10
Goto B
1→P
While fPart(PX)≠0 and P<1ᴇ10
  10P→P
End
PX→N
If fPart(N)=0
Goto F
// N/P and H/Q are the last two approximations of abs(X).
abs(X)→T
T→F
int(T)→N
1→P
1→H
0→Q
While abs(N/P-T)>1ᴇ⁻13*T and P≤9999
  F-int(F)→F
  // Nothing left but the match was not close enough: end the search.
  If F=0
  1ᴇ⁻9→F
  1/F→F
  int(F)→I
  IN+H→R
  N→H
  R→N
  IP+Q→R
  P→Q
  R→P
End
If P>9999
Goto G
If X<0
⁻N→N

Lbl F
If P=0
Goto C
If max(abs({N,P}))≥1ᴇ12
Goto B
If P<0
Then
  ⁻N→N
  ⁻P→P
End
P→G
If N≠0
gcd(abs(N),P)→G
N/G→N
P/G→P
int(abs(N)/P)→Q
abs(N)-PQ→R

// Whole numbers to text, one digit at a time.
{abs(N),P,Q,R}→ʟPM
For(I,1,4)
  ʟPM(I)→L
  " "→Str6
  Repeat L=0
    sub("0123456789",round(10fPart(L/10),0)+1,1)+Str6→Str6
    int(L/10)→L
  End
  sub(Str6,1,length(Str6)-1)→Str6
  If I=1
  Str6→Str7
  If I=2 and P≠1
  Str7+"/"+Str6→Str7
  If I=2
  Str6→Str8
  If I=3
  Str6→Str9
End
Str9+" "+Str6+"/"+Str8→Str9
If N<0
Then
  "⁻"+Str7→Str7
  "⁻"+Str9→Str9
End
ClrHome
Disp "FRACTION=",Str7,"DECIMAL=",N/P
// On a CE screen, 26 columns fit.
If Q>0 and P>1 and length(Str9)≤26
Disp "MIXED NUMBER=",Str9
Goto 8

Lbl A
ClrHome
Disp "USE REAL WHOLE","NUMBERS"
Goto 8
Lbl B
ClrHome
Disp "NUMBERS ARE TOO","LARGE"
Goto 8
Lbl C
ClrHome
Disp "A DENOMINATOR","CANNOT BE 0"
Goto 8
Lbl D
ClrHome
Disp "CANNOT DIVIDE","BY 0"
Goto 8
Lbl G
ClrHome
Disp "NO SIMPLE","FRACTION FOUND"

Lbl 8
Pause
DelVar ʟPM
DelVar Str6
DelVar Str7
DelVar Str8
DelVar Str9
Menu("FRACTIONS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
