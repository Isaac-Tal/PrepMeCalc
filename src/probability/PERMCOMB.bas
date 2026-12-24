// PrepMeCalc: Permutations & Combinations (prgmPERMCOMB)
// Ordered and unordered choices, factorials, and choices with repeats.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N,R    items and how many are chosen
// M      tool picked, 1 to 4        X  answer
// C      1 for combinations         I,T  loop counter and next factor
// L      digits still to print
// Str6 to Str7 are temporary and deleted at the end.

Lbl 1
Menu("PERMS AND COMBS","NPR: ORDERED",2,"NCR: UNORDERED",3,"FACTORIAL N!",4,"N^R: REPEATS",5,"MAIN MENU",9,"QUIT",0)
Lbl 2
1→M
"N NPR R="→Str7
ClrHome
Disp "PERMUTATIONS","ORDER MATTERS"
Goto A
Lbl 3
2→M
"N NCR R="→Str7
ClrHome
Disp "COMBINATIONS","ORDER IGNORED"
Goto A
Lbl 4
3→M
"N! IS"→Str7
ClrHome
Disp "FACTORIAL"
Goto A
Lbl 5
4→M
"N^R="→Str7
ClrHome
Disp "R CHOICES FROM N","REPEATS ALLOWED"

Lbl A
Input "N=",N
0→R
If M≠3
Input "R=",R
If imag(N)≠0 or imag(R)≠0
Goto E
If min(N,R)<0 or fPart(N)≠0 or fPart(R)≠0
Goto E
If max(N,R)≥ᴇ10
Goto L
ClrHome
1→X
If M=4
Goto P
If M=3 and N>69
Goto L
If M=3
N!→X
If M=3
Goto R
// More chosen than there are items: no ways.
If R>N
0→X
If X=0
Goto R
0→C
If M=2
Then
  1→C
  min(R,N-R)→R
End

// Multiply (N-I)/(1+I) or N-I, R times. I=⁻1 means the answer passed 9ᴇ99, within 170 steps at most.
0→I
While I≥0 and I<R
  N-I→T
  If X/(1+CI)>9ᴇ99/T
  Then
    ⁻1→I
  Else
    // Multiplying first keeps whole numbers exact. Dividing first avoids overflow.
    If X<ᴇ50
    Then
      XT/(1+CI)→X
    Else
      X/(1+CI)*T→X
    End
    If X<ᴇ13
    round(X,0)→X
    I+1→I
  End
End
If I<0
Goto L
Goto R

// 0^0 is an error on the calculator, but choosing nothing is 1 way.
Lbl P
If R=0
Goto R
If N>1 and Rlog(max(N,1))≥99.9
Goto L
N^R→X
If X<ᴇ13
round(X,0)→X

Lbl R
Disp Str7,X
If M≠3 and X=0
Disp "R IS MORE THAN N"
If X≥ᴇ13
Disp "(ROUNDED)"
If X<ᴇ10 or X≥ᴇ13
Goto 8

// The home screen rounds to 10 digits, so print all the digits.
Pause
X→L
" "→Str6
Repeat L=0
  sub("0123456789",round(10fPart(L/10),0)+1,1)+Str6→Str6
  int(L/10)→L
End
ClrHome
Disp "EXACT ANSWER",Str7,sub(Str6,1,length(Str6)-1)
Goto 8

Lbl E
ClrHome
Disp "USE WHOLE","NUMBERS, 0 OR","MORE"
Goto 8
Lbl L
ClrHome
Disp "TOO LARGE FOR","THE CALCULATOR"
If M=3
Disp "LARGEST IS 69!"

Lbl 8
Pause
DelVar Str6
DelVar Str7
Menu("PERMS AND COMBS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
