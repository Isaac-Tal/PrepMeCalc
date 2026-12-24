// PrepMeCalc: Two-Way Table Solver (prgmTWOWAY)
// Fills in totals and missing counts, then gives joint, marginal and conditional frequencies.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// R,C    rows and columns without totals (2 to 4)
// [J]    the table. Its last row and column are totals. ⁻1 means unknown.
// M      1 if every inside count is known, 2 if some are missing
// I,J    row and column              X  count
// Solving: S row balance, W its size, U unknowns in the row, L where the last one is,
//          K passes without news, H 1 while the table is on its side, E 1 if it cannot be right
// Results: X cell, A row total, B column total, T grand total
// [J], Str6, Str7 are temporary and deleted at the end.

Lbl 1
Menu("TWO-WAY TABLE","ENTER COUNTS",2,"MISSING VALUES",3,"MAIN MENU",9,"QUIT",0)
Lbl 2
1→M
Goto A
Lbl 3
2→M

Lbl A
ClrHome
Disp "TWO-WAY TABLE","SIZE, NO TOTALS"
Input "ROWS 2-4=",R
Input "COLUMNS 2-4=",C
ClrHome
If imag(R)≠0 or imag(C)≠0
Goto E
If min(R,C)<2 or max(R,C)>4 or fPart(R)≠0 or fPart(C)≠0
Goto E
If M=2
Then
  Disp "INCLUDE TOTALS.","ENTER ⁻1 FOR ANY","UNKNOWN VALUE"
  Pause
End
{R+1,C+1}→dim([J])
Fill(⁻1,[J])
For(I,1,R+M-1)
  "TOTAL ROW"→Str6
  If I≤R
  "ROW "+sub("1234",min(I,4),1)→Str6
  For(J,1,C+M-1)
    "TOTAL COLUMN"→Str7
    If J≤C
    "COLUMN "+sub("1234",min(J,4),1)→Str7
    Repeat K
      ClrHome
      Disp Str6,Str7
      Input "COUNT=",X
      imag(X)=0 and abs(X)<ᴇ12 and (real(X)≥0 or M=2 and X=⁻1)→K
      If K=0
      Then
        Disp "NOT VALID, ENTER","IT AGAIN"
        Pause
      End
    End
    X→[J](I,J)
  End
End
ClrHome
Disp "SOLVING"

// Each row must balance: counts minus total is 0. A row with one unknown gives that value.
// Turning the table on its side does the same for columns. If this gets stuck, no method can finish.
0→E
0→H
0→K
Repeat K≥2 and H=0
  K+1→K
  For(I,1,R+1)
    0→S
    0→W
    0→U
    For(J,1,C+1)
      [J](I,J)→X
      If X<0
      Then
        U+1→U
        J→L
      Else
        X+W→W
        If J>C
        ⁻X→X
        S+X→S
      End
    End
    If abs(S)≤1ᴇ⁻9W
    0→S
    If U=0 and S≠0
    1→E
    If U=1
    Then
      If L≤C
      ⁻S→S
      If S<0
      1→E
      abs(S)→[J](I,L)
      0→K
    End
  End
  [J]ᵀ→[J]
  R→X
  C→R
  X→C
  1-H→H
End
ClrHome
If E
Goto N
0→U
For(I,1,R+1)
  For(J,1,C+1)
    If [J](I,J)<0
    1→U
  End
End
If U
Goto U
[J](R+1,C+1)→T
If T=0
Goto Z

Lbl 4
ClrHome
Disp "LAST ROW AND","COLUMN = TOTALS"
Pause [J]
Lbl 5
Menu("TWO-WAY TABLE","FREQUENCIES",6,"SHOW TABLE",4,"AGAIN",7,"MAIN MENU",M9,"QUIT",M0)

Lbl 6
ClrHome
Disp "PICK A CELL"
Input "ROW=",I
Input "COLUMN=",J
ClrHome
If imag(I)≠0 or imag(J)≠0
Goto B
If min(I,J)<1 or I>R or J>C or fPart(I)≠0 or fPart(J)≠0
Goto B
[J](I,J)→X
[J](I,C+1)→A
[J](R+1,J)→B
Disp "COUNT=",X,"JOINT=",X/T,"ROW OR COLUMN=",(A+B-X)/T
Pause
ClrHome
Disp "MARGINAL","ROW/TOTAL=",A/T,"COLUMN/TOTAL=",B/T
Pause
ClrHome
Disp "CONDITIONAL"
If A=0
Disp "ROW TOTAL IS 0"
If A≠0
Disp "COL GIVEN ROW=",X/A
If B=0
Disp "COL TOTAL IS 0"
If B≠0
Disp "ROW GIVEN COL=",X/B
Pause
// Whole counts with a total this small always reduce to fractions the calculator can show.
If fPart(X)+fPart(A)+fPart(B)+fPart(T)≠0 or T≥ᴇ4
Goto 5
ClrHome
Disp "EXACT ANSWERS","JOINT=",X/T►Frac
Disp "ROW/TOTAL=",A/T►Frac
Disp "COLUMN/TOTAL=",B/T►Frac
Pause
ClrHome
Disp "EXACT ANSWERS"
Disp "ROW OR COLUMN=",(A+B-X)/T►Frac
If A≠0
Disp "COL GIVEN ROW=",X/A►Frac
If B≠0
Disp "ROW GIVEN COL=",X/B►Frac
Pause
Goto 5
Lbl B
Disp "NO SUCH CELL"
Pause
Goto 5

Lbl E
Disp "USE 2, 3 OR 4","ROWS AND COLUMNS"
Goto 8
Lbl N
Disp "NOT POSSIBLE:","THE COUNTS DO","NOT MATCH THE","TOTALS"
Goto 8
Lbl U
Disp "NOT ENOUGH","VALUES TO FILL","IN THE TABLE"
Goto 8
Lbl Z
Disp "ALL COUNTS ARE 0"

Lbl 8
Pause
Menu("TWO-WAY TABLE","AGAIN",7,"MAIN MENU",M9,"QUIT",M0)
Lbl 7
DelVar [J]
Goto 1
Lbl M9
DelVar [J]
DelVar Str6
DelVar Str7
Lbl 9
Return
Lbl M0
DelVar [J]
DelVar Str6
DelVar Str7
Lbl 0
Stop
