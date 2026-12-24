// PrepMeCalc: Radical Simplifier (prgmRADICAL)
// Simplifies √(N), √(A/B), A√(B)/C and cube roots, with no root left in the denominator.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// The value is always P*root(N)/Q.
// K      2 for a square root, 3 for a cube root
// J      1 if the answer is imaginary (square root of a negative number)
// L      part of N not yet checked   S  factor that came out of the root
// A,B,C  numbers as entered          G,I,T are working values.
// ʟPM and Str6 to Str8 are temporary and deleted at the end.

Lbl 1
ClrHome
1→P
1→Q
2→K
Menu("RADICALS","√(N)",2,"√(A/B)",3,"A√(B)/C",4,"CUBE ROOT OF N",5)
Lbl 5
3→K
Lbl 2
If K=2
Disp "SIMPLIFY √(N)"
If K=3
Disp "SIMPLIFY ³√(N)"
Input "N=",N
Goto 6
Lbl 3
Disp "SIMPLIFY √(A/B)"
Input "A=",A
Input "B=",B
If max(abs(imag({A,B})))>0
Goto A
If max(abs(fPart({A,B})))>0
Goto A
If max(abs({A,B}))>1ᴇ8
Goto B
If B=0
Goto C
1→G
If A≠0
gcd(abs(A),abs(B))→G
AB/G²→N
abs(B)/G→Q
Goto 6
Lbl 4
Disp "SIMPLIFY A√(B)/C"
Input "A=",P
Input "B=",N
Input "C=",Q
Lbl 6
If max(abs(imag({P,N,Q})))>0
Goto A
If max(abs(fPart({P,N,Q})))>0
Goto A
If Q=0
Goto C
If abs(N)>1ᴇ8 or max(abs({P,Q}))>1ᴇ8
Goto B
If Q<0
⁻P→P
abs(Q)→Q
0→J
If N<0 and K=2
1→J
If N<0 and K=3
⁻P→P
abs(N)→N
ClrHome
If PN=0
Goto D

// Trial division up to the cube root of what is left.
1→S
N→L
1→N
2→I
While I³≤L
  While fPart(L/I^K)=0
    L/I^K→L
    SI→S
  End
  While fPart(L/I)=0
    L/I→L
    NI→N
  End
  I+1+(I>2)→I
End
// For square roots, L is now 1, a prime, a prime squared, or two different primes.
round(√(L),0)→T
If K=2 and T²-L=0
Then
  ST→S
  1→L
End
NL→N
PS→P
gcd(abs(P),Q)→G
P/G→P
Q/G→Q

// Whole numbers to text, one digit at a time.
{abs(P),N,Q}→ʟPM
" "→Str7
If P<0
" ⁻"→Str7
For(I,1,3)
  ʟPM(I)→L
  " "→Str6
  Repeat L=0
    sub("0123456789",round(10fPart(L/10),0)+1,1)+Str6→Str6
    int(L/10)→L
  End
  sub(Str6,1,length(Str6)-1)→Str6
  // The outside number is left out when it is 1 and something follows it.
  If I=1 and (abs(P)≠1 or (N=1 and J=0))
  Str7+Str6→Str7
  If I=1 and J
  Str7+"𝑖"→Str7
  If I=2 and N≠1
  Then
    If K=2
    "√("→Str8
    If K=3
    "³√("→Str8
    Str7+Str8+Str6+")"→Str7
  End
  If I=3 and Q≠1
  Str7+"/"+Str6→Str7
End
Disp "SIMPLIFIED=",sub(Str7,2,length(Str7)-1)
P/Q*√(N)→X
If K=3
P/Q*³√(N)→X
If J=0
Disp "DECIMAL=",X
If J
Disp "DECIMAL=",X𝑖
Goto 8

Lbl D
Disp "SIMPLIFIED=",0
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
Disp "THE DENOMINATOR","CANNOT BE 0"

Lbl 8
Pause
DelVar ʟPM
DelVar Str6
DelVar Str7
DelVar Str8
Menu("RADICALS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
