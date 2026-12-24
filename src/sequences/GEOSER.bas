// PrepMeCalc: Geometric Series (prgmGEOSER)
// Finite sums, convergent infinite sums, and A1 or R from an infinite sum.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,R    first term and common ratio     N  number of terms
// S      sum                             X  the answer to show, labeled by Str6
// K,Q,T  work for the finite sum
// ʟPM and Str6 are temporary and deleted at the end.

Lbl 1
Menu("GEOM SERIES","FINITE SUM",2,"INFINITE SUM",3,"A1 FROM SUM",4,"R FROM SUM",5,"QUIT",0)

Lbl 2
ClrHome
Disp "FINITE SUM"
Input "A1=",A
Input "R=",R
Input "N=",N
{A,R,N}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If N<1 or N≥1ᴇ10 or fPart(N)≠0
Goto C
If max(abs(ʟPM))≥1ᴇ25
Goto 7
If N*max(0,log(abs(R)+(R=0)))+log(N)+log(abs(A)+1)≥99
Goto 7
// Doubling: T is 1+R+...+R^(k-1) and Q is R^k for k=1,2,4,8...
// Unlike (1-R^N)/(1-R), this needs no special case for R=1 and stays accurate near it.
0→S
1→T
R→Q
N→K
While K>0
  If fPart(K/2)≠0
  T+QS→S
  int(K/2)→K
  If K>0
  Then
    T(1+Q)→T
    Q²→Q
  End
End
AS→X
"SUM="→Str6
ClrHome
Disp "SUM OF N TERMS"
Goto A

Lbl 3
ClrHome
Disp "INFINITE SUM","A1/(1-R)"
Input "A1=",A
Input "R=",R
{A,R}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If max(abs(ʟPM))≥1ᴇ25
Goto 7
ClrHome
If A=0
Goto D
If abs(R)-1≥0
Goto E
A/(1-R)→X
"SUM="→Str6
Disp "CONVERGES"
Goto A

Lbl 4
ClrHome
Disp "A1 FROM THE","INFINITE SUM"
Input "SUM=",S
Input "R=",R
{S,R}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If max(abs(ʟPM))≥1ᴇ25
Goto 7
ClrHome
If abs(R)-1≥0
Goto E
S(1-R)→X
"A1="→Str6
Goto A

Lbl 5
ClrHome
Disp "R FROM THE","INFINITE SUM"
Input "SUM=",S
Input "A1=",A
{S,A}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If max(abs(ʟPM))≥1ᴇ25 or (S≠0 and abs(S)≤1ᴇ⁻25)
Goto 7
ClrHome
If A=0
Goto G
If S=0
Goto F
1-A/S→X
If abs(X)-1≥0
Goto F
"R="→Str6

Lbl A
Disp Str6,X
// A fraction with a small denominator also gets an exact page.
If abs(X)≥1000
Goto 8
If abs(X-round(X,0))<1ᴇ⁻9 or abs(5040X-round(5040X,0))>1ᴇ⁻6
Goto 8
Pause
ClrHome
Disp "EXACT VALUE"
// Going through 5040ths removes rounding errors that could stop ►Frac.
round(5040X,0)/5040→X
Disp Str6,X►Frac
Goto 8

Lbl D
Disp "SUM=",0,"EVERY TERM IS 0"
Goto 8
Lbl E
Disp "NO FINITE SUM","THE SERIES","DIVERGES. R MUST","BE BETWEEN","⁻1 AND 1"
Goto 8
Lbl F
Disp "NO SOLUTION","R WOULD NOT BE","BETWEEN ⁻1 AND 1"
Goto 8
// Every term is 0, so the sum must be 0 and any ratio fits.
Lbl G
Disp "EVERY TERM IS 0"
If S=0
Disp "INFINITELY MANY","SOLUTIONS"
If S≠0
Disp "NO SOLUTION"
Goto 8

Lbl C
ClrHome
Disp "N MUST BE WHOLE,","FROM 1 TO","9999999999"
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
Menu("GEOM SERIES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
