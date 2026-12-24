// PrepMeCalc: Matrix Toolkit (prgmMATRIX)
// Product, determinant, inverse and reduced row echelon form, for sizes up to 6 by 6.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// T      tool: 1 multiply, 2 determinant, 3 inverse, 4 RREF
// R,C    rows and columns of A      N  columns of B
// [H]    matrix A, then the row-reduced matrix    [I]  matrix B    [J]  result
// S      product of the row scales  D  determinant
// F      1 if an entry is not whole Z  1 if a tiny pivot was treated as 0
// P      next pivot row             Q  best row to swap in     M  pivot, scale or largest size
// I,J,K  loop counters              X  one entry               O  1 if X is acceptable
// The rows are reduced here instead of with rref( and det( so that rounding error
// cannot pass for a pivot and make a singular matrix look invertible.

Lbl 1
Menu("MATRIX TOOLKIT","MULTIPLY A*B",A,"DETERMINANT",B,"INVERSE",C,"RREF",D,"MAIN MENU",9,"QUIT",0)
Lbl A
1→T
Goto 2
Lbl B
2→T
Goto 2
Lbl C
3→T
Goto 2
Lbl D
4→T

Lbl 2
ClrHome
Disp "SIZE OF MATRIX A","1 TO 6 EACH WAY"
Input "ROWS=",R
R→C
If T=1 or T=4
Input "COLUMNS=",C
1→N
If T=1
Input "COLUMNS IN B=",N
{R,C,N}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If min(ʟPM)<1 or max(ʟPM)>6 or max(fPart(ʟPM))>0
Goto 6

{R,C}→dim([H])
{C,N}→dim([I])
0→F
For(K,1,1+(T=1))
  R→P
  C→Q
  If K=2
  Then
    C→P
    N→Q
  End
  For(I,1,P)
    For(J,1,Q)
      ClrHome
      If K=1
      Disp "MATRIX A"
      If K=2
      Disp "MATRIX B"
      Disp "ROW AND COLUMN=",{I,J}
      Repeat O
        Input "ENTRY=",X
        imag(X)=0 and abs(X)<1ᴇ7 and (X=0 or abs(X)≥1ᴇ⁻5)→O
        If O=0
        ClrHome
        If O=0
        Disp "USE 0 OR A SIZE","1ᴇ⁻5 TO 1ᴇ7","ROW AND COLUMN=",{I,J}
      End
      If fPart(X)≠0
      1→F
      If K=1
      X→[H](I,J)
      If K=2
      X→[I](I,J)
    End
  End
End
ClrHome
If T>1
Goto 3
[H][I]→[J]
Disp "A*B="
Pause [J]
Goto 7

// Gauss-Jordan elimination. First scale each row by a power of 10 so its largest entry is 0.1 to 1.
Lbl 3
If T=3
augment([H],identity(R))→[H]
1→S
1→D
1→P
0→Z
For(I,1,R)
  0→M
  For(J,1,C)
    max(M,abs([H](I,J)))→M
  End
  If M>0
  Then
    10^(⁻1-int(log(M)))→M
    *row(M,[H],I)→[H]
    MS→S
  End
End
For(J,1,C)
  If P≤R
  Then
    P→Q
    For(I,P,R)
      If abs([H](I,J))>abs([H](Q,J))
      I→Q
    End
    [H](Q,J)→M
    If abs(M)≤1ᴇ⁻12
    Then
      0→D
      If M≠0
      1→Z
      For(I,P,R)
        0→[H](I,J)
      End
    Else
      MD→D
      If Q≠P
      Then
        rowSwap([H],P,Q)→[H]
        ⁻D→D
      End
      *row(1/M,[H],P)→[H]
      1→[H](P,J)
      For(I,1,R)
        If I≠P
        *row+(⁻[H](I,J),[H],P,I)→[H]
      End
      P+1→P
    End
  End
End
// With whole numbers of ordinary size, a pivot this small can only be a true 0.
If F=0 and S≥1ᴇ⁻10
0→Z
If T=2
Goto 4
If T=3 and D=0
Goto 5

// Copy the result to [J] and remove rounding noise.
0→M
C(T=3)→Q
{R,C}→dim([J])
For(I,1,R)
  For(J,1,C)
    [H](I,J+Q)→X
    If abs(X-round(X,9))≤1ᴇ⁻11*abs(X)
    round(X,9)→X
    X→[J](I,J)
    max(M,abs(X))→M
  End
End
0→F
For(I,1,R)
  For(J,1,C)
    [J](I,J)→X
    If abs(X)<1ᴇ⁻12*M
    0→[J](I,J)
    If fPart([J](I,J))≠0
    1→F
  End
End
If T=3
Disp "INVERSE="
If T=4
Disp "RREF="
Pause [J]
ClrHome
If F
Disp "AS FRACTIONS=",[J]►Frac
If F
Pause
ClrHome
If T=4
Disp "RANK=",P-1
If T=4 and Z
Disp "(TO 12 DIGITS)"
If T=3
Disp "DETERMINANT=",D/S
Goto 8

Lbl 4
D/S→D
If F=0 and abs(D)<1ᴇ10
round(D,0)→D
Disp "DETERMINANT=",D
If D=0
Disp "SINGULAR MATRIX"
If Z
Disp "(TO 12 DIGITS)"
Goto 8
Lbl 5
Disp "DETERMINANT=",0,"SINGULAR MATRIX","NO INVERSE"
If Z
Disp "(TO 12 DIGITS)"
Goto 8
Lbl 6
ClrHome
Disp "SIZES MUST BE","WHOLE NUMBERS","FROM 1 TO 6"

Lbl 8
Pause
Lbl 7
DelVar ʟPM
DelVar [H]
DelVar [I]
DelVar [J]
Menu("MATRIX TOOLKIT","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
