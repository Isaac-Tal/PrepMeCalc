// PrepMeCalc: Expected Value (prgmEXPVALUE)
// Expected value, variance and standard deviation of a table of outcomes.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N      number of outcomes         M  1 for probabilities, 2 for counts
// ʟPMX   values                     ʟPMP  their probabilities or counts
// X,P    row being entered          J  1 when that row is valid
// S      sum of ʟPMP                E,Q  expected value and variance
// T,U,V,W,X  fraction search: V is the denominator of X=abs(E)
// ʟPMX, ʟPMP are temporary and deleted at the end.

Lbl 1
Menu("EXPECTED VALUE","PROBABILITIES",2,"COUNTS",3,"MAIN MENU",9,"QUIT",0)
Lbl 2
1→M
Goto A
Lbl 3
2→M

Lbl A
ClrHome
Disp "EXPECTED VALUE","OUTCOMES, 1-99"
Input "HOW MANY=",N
If imag(N)≠0
Goto E
If N<1 or N>99 or fPart(N)≠0
Goto E
N→dim(ʟPMX)
N→dim(ʟPMP)
For(I,1,N)
  Repeat J
    ClrHome
    Disp "OUTCOME NUMBER",I
    Input "VALUE=",X
    If M=1
    Input "PROBABILITY=",P
    If M=2
    Input "COUNT=",P
    imag(X)=0 and imag(P)=0 and real(P)≥0 and max(abs(X),abs(P))<ᴇ40→J
    If M=1 and real(P)-1>0
    0→J
    If J=0
    Then
      Disp "NOT VALID, ENTER","THIS ROW AGAIN"
      Pause
    End
  End
  X→ʟPMX(I)
  P→ʟPMP(I)
End

ClrHome
sum(ʟPMP)→S
If M=1 and abs(S-1)>1ᴇ⁻9
Goto P
If S=0
Goto Z
ʟPMP/S→ʟPMP
sum(ʟPMXʟPMP)→E
// Outcomes that cancel can leave a tiny rounding error instead of 0.
If abs(E)<1ᴇ⁻12sum(abs(ʟPMXʟPMP))
0→E
sum((ʟPMX-E)²ʟPMP)→Q
If Q<1ᴇ⁻24max(abs(ʟPMX))²
0→Q
Disp "EXPECTED VALUE=",E,"VARIANCE=",Q,"STD DEV=",√(Q)
Pause

// Continued fractions find the denominator V. Skip the page if there is no small one.
abs(E)→X
0→U
1→V
X→W
While V<ᴇ4 and abs(XV-round(XV,0))>3ᴇ⁻13XV
  fPart(W)⁻¹→W
  Vint(W)+U→T
  V→U
  T→V
End
If V=1 or V≥ᴇ4 or XV≥ᴇ5
Goto 7
If E<0
⁻X→X
ClrHome
Disp "EXACT ANSWER","EXPECTED VALUE=",round(XV,0)/V►Frac
Goto 8

Lbl E
ClrHome
Disp "USE A WHOLE","NUMBER FROM","1 TO 99"
Goto 8
Lbl P
Disp "PROBABILITIES","MUST ADD TO 1.","YOURS ADD TO",S,"TO SCALE THEM,","USE COUNTS"
Goto 8
Lbl Z
Disp "ALL COUNTS ARE 0"

Lbl 8
Pause
Lbl 7
DelVar ʟPMX
DelVar ʟPMP
Menu("EXPECTED VALUE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
