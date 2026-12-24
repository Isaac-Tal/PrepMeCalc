// PrepMeCalc: Remainder Calculator (prgmREMAINDR)
// Quotient and remainder of whole numbers, and the remainder of a power.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B  number and divisor        K  exponent
// Q,R  quotient and remainder    P  A to a power of 2, reduced by B

Lbl 1
Menu("REMAINDERS","DIVIDE A BY B",2,"POWER A^K BY B",3,"QUIT",0)

Lbl 2
ClrHome
Disp "DIVIDE A BY B"
Input "A=",A
Input "B=",B
If imag(A)≠0 or imag(B)≠0
Goto 6
If B=0
Goto 5
If max(abs({A,B}))≥1ᴇ10 or max(abs(fPart({A,B})))>0
Goto 6
// The remainder is never negative, so round toward the side that keeps it at 0 or above.
int(A/abs(B))→Q
A-abs(B)Q→R
If B<0
⁻Q→Q
ClrHome
Disp "QUOTIENT=",Q,"REMAINDER=",R,"DECIMAL A/B=",A/B
If R=0
Disp "B DIVIDES A"
Goto 8

Lbl 3
ClrHome
Disp "REMAINDER OF A^K","B=10 GIVES THE","LAST DIGIT"
Input "A=",A
Input "K=",K
Input "B=",B
If imag(A)≠0 or imag(B)≠0 or imag(K)≠0
Goto 6
If B=0
Goto 5
If max(abs({A,K}))≥1ᴇ10 or max(abs(fPart({A,B,K})))>0
Goto 6
// With B up to 1000000, every product below stays exact in 14 digits.
If K<1 or B<1 or B>1000000
Goto 4
A-Bint(A/B)→P
1→R
// Repeated squaring, one binary digit of K at a time.
While K>0
  If fPart(K/2)≠0
  RP-Bint(RP/B)→R
  P²-Bint(P²/B)→P
  int(K/2)→K
End
ClrHome
Disp "REMAINDER=",R
Goto 8

Lbl 4
ClrHome
Disp "USE K FROM 1 UP","AND B FROM 1 TO","1000000"
Goto 8
Lbl 5
ClrHome
Disp "CANNOT DIVIDE BY","0"
Goto 8
Lbl 6
ClrHome
Disp "USE WHOLE","NUMBERS WITH AT","MOST 10 DIGITS"

Lbl 8
Pause
Menu("REMAINDERS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
