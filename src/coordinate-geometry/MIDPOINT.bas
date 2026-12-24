// PrepMeCalc: Midpoint Calculator (prgmMIDPOINT)
// Midpoint of a segment, or the missing endpoint when the midpoint is known.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B  first endpoint
// C,D  second endpoint, or the midpoint
// T    1 midpoint, 2 missing endpoint
// X,Y  answer
// ʟPM is temporary and deleted at the end.

Lbl 1
ClrHome
Menu("MIDPOINT","FIND MIDPOINT",2,"FIND ENDPOINT",3)
Lbl 2
1→T
Goto 4
Lbl 3
2→T
Lbl 4
ClrHome
If T=1
Disp "MIDPOINT OF","(X1,Y1),(X2,Y2)"
If T=2
Disp "MISSING ENDPOINT","M IS MIDPOINT"
Input "X1=",A
Input "Y1=",B
If T=1
Then
  Input "X2=",C
  Input "Y2=",D
Else
  Input "MX=",C
  Input "MY=",D
End
{A,B,C,D}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, products and quotients could overflow.
If max(abs(ʟPM))≥1ᴇ15 or max((ʟPM≠0)(abs(ʟPM)<1ᴇ⁻15))
Goto 7
ClrHome
If T=1
Disp "MIDPOINT X=",(A+C)/2,"MIDPOINT Y=",(B+D)/2
If T=1
Goto 8
2C-A→X
2D-B→Y
// A difference this small is only rounding error.
If abs(X)≤1ᴇ⁻12abs(A)
0→X
If abs(Y)≤1ᴇ⁻12abs(B)
0→Y
Disp "ENDPOINT X=",X,"ENDPOINT Y=",Y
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
Menu("MIDPOINT","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
