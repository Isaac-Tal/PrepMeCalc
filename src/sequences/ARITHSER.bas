// PrepMeCalc: Arithmetic Series (prgmARITHSER)
// Sum of a finite arithmetic series, or the number of terms that gives a sum.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,L    first and last term      D  common difference
// N      number of terms          S  sum
// J      tool: 1 uses D, 0 uses L
// B,C    from the quadratic DN²+BN-2S=0: B and the discriminant
// X,Y,T  possible values of N     I,Z  loop counter, solutions found
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("ARITH SERIES","USE A1, D, N",2,"USE A1, AN, N",3,"USE A1, AN, D",4,"N FROM SUM",5,"QUIT",0)

Lbl 2
ClrHome
Disp "SUM OF N TERMS","A1+...+AN"
Input "A1=",A
Input "D=",D
Input "N=",N
0→L
1→J
Goto B
Lbl 3
ClrHome
Disp "SUM OF N TERMS","N(A1+AN)/2"
Input "A1=",A
Input "AN=",L
Input "N=",N
0→D
0→J

// Checks for both tools above
Lbl B
{A,D,L,N}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If max(abs(ʟPM))≥1ᴇ25
Goto 7
If N<1 or N≥1ᴇ10 or fPart(N)≠0
Goto C
If J
A+(N-1)D→L

// Results. A sum that is tiny next to its parts is only rounding error.
Lbl A
If abs(L)≤1ᴇ⁻12*abs(A)
0→L
A+L→S
If abs(S)≤1ᴇ⁻12*abs(A)
0→S
NS/2→S
ClrHome
Disp "SUM=",S,"N=",N,"AN=",L
// Fractions with small denominators also get an exact page.
{S,L}→ʟPM
If max(abs(ʟPM))≥1000
Goto 8
If max(abs(ʟPM-round(ʟPM,0)))<1ᴇ⁻9 or max(abs(5040ʟPM-round(5040ʟPM,0)))>1ᴇ⁻6
Goto 8
Pause
ClrHome
// Going through 5040ths removes rounding errors that could stop ►Frac.
round(5040ʟPM,0)/5040→ʟPM
Disp "EXACT VALUES"
Disp "SUM=",ʟPM(1)►Frac
Disp "AN=",ʟPM(2)►Frac
Goto 8

Lbl 4
ClrHome
Disp "SUM FROM A1 TO","AN IN STEPS OF D"
Input "A1=",A
Input "AN=",L
Input "D=",D
{A,L,D}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If max(abs(ʟPM))≥1ᴇ25 or (D≠0 and abs(D)≤1ᴇ⁻25)
Goto 7
If D=0
Goto D
(L-A)/D+1→X
round(X,0)→N
If N≥1 and abs((N-1)D-(L-A))≤1ᴇ⁻13*(abs(L)+abs(A))
Goto A
ClrHome
Disp "NO SOLUTION","AN IS NOT A TERM","THE FORMULA","GIVES N=",X
Goto 8
Lbl D
ClrHome
Disp "D=0, SO EVERY","TERM IS A1"
If L-A=0
Disp "INFINITELY MANY","SOLUTIONS"
If L-A≠0
Disp "NO SOLUTION"
Goto 8

Lbl 5
ClrHome
Disp "FIND N FROM SUM"
Input "A1=",A
Input "D=",D
Input "SUM=",S
{A,D,S}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If max(abs(ʟPM))≥1ᴇ25 or (D≠0 and abs(D)≤1ᴇ⁻25) or (A≠0 and abs(A)≤1ᴇ⁻25)
Goto 7
ClrHome
If A=0 and D=0
Goto E
If D=0
Then
  S/A→X
  X→Y
Else
  2A-D→B
  B²+8DS→C
  If abs(C)≤1ᴇ⁻12*B²
  0→C
  If C<0
  Then
    0→X
    0→Y
  Else
    (⁻B-√(C))/(2D)→X
    (⁻B+√(C))/(2D)→Y
  End
End
// Only whole numbers from 1 up count, and each one is checked in the sum formula.
0→Z
For(I,1,2)
  round(min(X,Y),0)→T
  If I=2
  round(max(X,Y),0)→T
  If T≥1 and (I=1 or round(X,0)≠round(Y,0))
  Then
    If abs(T(2A+(T-1)D)-2S)≤1ᴇ⁻13*(abs(2AT)+abs(T(T-1)D))
    Then
      Z+1→Z
      Disp "N=",T
    End
  End
End
If Z=2
Disp "BOTH ANSWERS","WORK"
If Z=0
Disp "NO SOLUTION","NO WHOLE NUMBER","OF TERMS HAS","THIS SUM"
Goto 8
Lbl E
Disp "ALL TERMS ARE 0"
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
Menu("ARITH SERIES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
