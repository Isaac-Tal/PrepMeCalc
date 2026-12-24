// PrepMeCalc: Binomial Theorem (prgmBINOMTHM)
// Coefficients of (AX+BY)^N: the full expansion, one term by number, or one power of X.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,N  the binomial          T  tool: 1 expansion, 2 term number, 3 power of X
// K      term counter from 0   P,Q  first and last K to show
// C      coefficient           W  1 if A and B are whole
// J,E    build the powers      Str8  text such as X^3Y^2

Lbl 1
Menu("BINOMIAL THEOREM","FULL EXPANSION",A,"TERM NUMBER",B,"POWER OF X",C,"MAIN MENU",9,"QUIT",0)
Lbl A
1→T
Goto 2
Lbl B
2→T
Goto 2
Lbl C
3→T
Lbl 2
ClrHome
Disp "(AX+BY)^N","NO Y? IGNORE IT"
Input "A=",A
Input "B=",B
Input "N=",N
{A,B,N}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 5
If A=0 or B=0
Goto 5
If N<1 or N>50 or fPart(N)≠0
Goto 6
// No term can be larger than (abs(A)+abs(B))^N.
If Nlog(abs(A)+abs(B))≥98
Goto 7
0→P
N→Q
If T=1
Goto 3
If T=2
Input "TERM NUMBER=",P
If T=3
Input "POWER OF X=",P
If imag(P)≠0
Goto 4
If T=2
P-1→P
If T=3
N-P→P
If P<0 or P>N or fPart(P)≠0
Goto 4
P→Q

Lbl 3
fPart(A)=0 and fPart(B)=0→W
ClrHome
For(K,P,Q)
  // Write the powers, leaving out exponents of 0 and 1.
  " "→Str8
  For(J,1,2)
    K→E
    If J=1
    N-K→E
    If E>0
    Str8+sub("XY",J,1)→Str8
    If E>1
    Str8+"^"→Str8
    If E≥10
    Str8+sub("0123456789",int(E/10)+1,1)→Str8
    If E>1
    Str8+sub("0123456789",round(10fPart(E/10),0)+1,1)→Str8
  End
  (N nCr K)A^(N-K)B^K→C
  If W and abs(C)<1ᴇ10
  round(C,0)→C
  Disp sub(Str8,2,length(Str8)-1)+" COEF=",C
  If fPart((K-P+1)/3)=0 and K<Q
  Then
    Pause
    ClrHome
  End
End
If T>1
Disp "N CHOOSE K=",N nCr P
If T>1 and fPart(C)≠0
Disp "EXACT COEF=",C►Frac
If W and abs(C)≥1ᴇ10
Disp "(ROUNDED)"
Goto 8

Lbl 4
ClrHome
If T=2
Disp "TERM MUST BE","WHOLE, 1 TO N+1"
If T=3
Disp "POWER MUST BE","WHOLE, 0 TO N"
Goto 8
Lbl 5
ClrHome
Disp "A AND B MUST BE","REAL AND NOT 0"
Goto 8
Lbl 6
ClrHome
Disp "N MUST BE WHOLE,","1 TO 50"
Goto 8
Lbl 7
ClrHome
Disp "TERMS ARE TOO","LARGE"

Lbl 8
Pause
DelVar ʟPM
DelVar Str8
Menu("BINOMIAL THEOREM","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
