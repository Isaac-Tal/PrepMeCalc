// PrepMeCalc: Percentage Change (prgmPCTCHNG)
// Finds a percent change, applies one, or combines several in a row.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z    chosen tool, 1 to 4
// A,B  old and new value      P  percent
// F    combined factor        N  number of changes entered
// E    input problem: 1 not real, 2 too large, 3 drop over 100%
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("PERCENT CHANGE","FIND % CHANGE",A,"INCREASE BY %",B,"DECREASE BY %",C,"SUCCESSIVE",D,"MAIN MENU",9)
Lbl A
1→Z
Goto 2
Lbl B
2→Z
Goto 2
Lbl C
3→Z
Goto 2
Lbl D
4→Z

Lbl 2
ClrHome
0→B
0→P
If Z=1
Disp "FIND % CHANGE"
If Z=2
Disp "INCREASE BY %"
If Z=3
Disp "DECREASE BY %"
If Z=4
Disp "SEVERAL CHANGES"
Input "OLD VALUE=",A
If Z=1
Input "NEW VALUE=",B
If Z=2 or Z=3
Input "PERCENT=",P
ClrHome
{A,B,P}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, a product or quotient could overflow.
If max(abs(ʟPM))≥1ᴇ30 or min(abs(ʟPM)+(ʟPM=0))≤1ᴇ⁻30
Goto 7
If Z=4
Goto 4
If Z=1
Goto 3
If P<0 or Z=3 and P>100
Goto 5
If Z=3
⁻P→P
A(1+P/100)→B
Disp "NEW VALUE=",B,"CHANGE=",B-A
Goto 8

Lbl 3
If A=0
Disp "OLD VALUE CANNOT","BE 0"
If A=0
Goto 8
100(B-A)/abs(A)→P
If P>0
Disp "INCREASE"
If P<0
Disp "DECREASE"
If P=0
Disp "NO CHANGE"
Disp "% CHANGE=",P,"DIFFERENCE=",B-A
If A<0
Disp "(% OF ABS(OLD))"
Goto 8

// Successive changes multiply, so keep one running factor.
Lbl 4
1→F
0→N
0→E
Repeat P=0 or E
  ClrHome
  Disp "CHANGE NUMBER",N+1,"USE ⁻ FOR A DROP","0 TO FINISH"
  Input "CHANGE %=",P
  imag(P)≠0→E
  real(P)→P
  If abs(P)≥1ᴇ30
  2→E
  If P<⁻100
  3→E
  If E=0
  Then
    N+(P≠0)→N
    F(1+P/100)→F
    If F≥1ᴇ30
    2→E
  End
End
ClrHome
If E=1
Goto 6
If E=2
Goto 7
If E=3
Goto 5
Disp "CHANGES=",N,"FINAL VALUE=",AF,"TOTAL % CHANGE=",100(F-1)
Goto 8

Lbl 5
Disp "PERCENT MUST BE","0 OR MORE, AND A","DROP IS AT MOST","100"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("PERCENT CHANGE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
