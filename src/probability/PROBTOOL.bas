// PrepMeCalc: Probability Toolkit (prgmPROBTOOL)
// Single, independent, dependent and conditional events, and the A OR B rule.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,C  numbers as entered (C is P(A AND B) in the A OR B tool, else 0)
// M      tool picked, 3 to 6        X  main answer, also shown as a fraction
// D      difference that may be only rounding error
// T,U,V,W  fraction search: V is the denominator
// ʟPM, Str6 are temporary and deleted at the end.

Lbl 1
Menu("PROBABILITY","SINGLE EVENT",2,"INDEPENDENT",3,"DEPENDENT",4,"CONDITIONAL",5,"A OR B",6,"MAIN MENU",9,"QUIT",0)

Lbl 2
ClrHome
Disp "SINGLE EVENT","FAVORABLE/TOTAL"
Input "FAVORABLE=",A
Input "TOTAL=",B
If imag(A)≠0 or imag(B)≠0
Goto E
If A<0 or B≤0 or A-B>0
Goto E
A/B→X
"P(EVENT)="→Str6
ClrHome
Disp Str6,X,"P(NOT EVENT)=",(B-A)/B
Goto F

Lbl 3
3→M
ClrHome
Disp "INDEPENDENT","A AND B"
Input "P(A)=",A
Input "P(B)=",B
Goto V
Lbl 4
4→M
ClrHome
Disp "DEPENDENT","A, THEN B"
Input "P(A)=",A
Input "P(B GIVEN A)=",B
Goto V
Lbl 5
5→M
ClrHome
Disp "CONDITIONAL","A GIVEN B"
Input "P(A AND B)=",A
Input "P(B)=",B
Goto V
Lbl 6
6→M
ClrHome
Disp "A OR B","P(A)+P(B)-BOTH"
Input "P(A)=",A
Input "P(B)=",B
Input "P(A AND B)=",C

// Every number must be a probability.
Lbl V
If M≠6
0→C
{A,B,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto P
If min(ʟPM)<0 or max(ʟPM)-1>0
Goto P
"P(A AND B)="→Str6
AB→X
ClrHome
If M=4
Goto D
If M=5
Goto C
If M=6
Goto U

Disp Str6,X,"P(A OR B)=",A+B(1-A),"P(NEITHER)=",(1-A)(1-B)
Pause
ClrHome
Disp "P(ONLY A)=",A(1-B),"P(ONLY B)=",B(1-A),"P(EXACTLY ONE)=",A(1-B)+B(1-A)
Goto F

Lbl D
Disp Str6,X,"P(A, NOT B)=",A(1-B),"P(NOT A)=",1-A
Goto F

Lbl C
If B=0
Goto Z
If A>B
Goto N
min(1,A/B)→X
"P(A GIVEN B)="→Str6
Disp Str6,X,"NOT A GIVEN B=",max(0,(B-A)/B)
Goto F
Lbl Z
Disp "P(B) IS 0, SO","P(A GIVEN B) IS","UNDEFINED"
Goto 8

Lbl U
// The small allowance is for rounded fractions such as 1/3.
If C>min(A,B) or A+B-C-1>1ᴇ⁻11
Goto N
min(1,A+B-C)→X
"P(A OR B)="→Str6
Disp Str6,X
1-X→D
If D<1ᴇ⁻12
0→D
Disp "P(NEITHER)=",D
A+B-2C→D
If D<1ᴇ⁻12(A+B)
0→D
Disp "P(EXACTLY ONE)=",D

// Continued fractions find the denominator V of X. Skip the page if there is no small one.
Lbl F
Pause
0→U
1→V
X→W
While V<ᴇ4 and abs(XV-round(XV,0))>3ᴇ⁻13XV
  fPart(W)⁻¹→W
  Vint(W)+U→T
  V→U
  T→V
End
If V=1 or V≥ᴇ4
Goto 7
ClrHome
Disp "EXACT ANSWER",Str6,round(XV,0)/V►Frac
Goto 8

Lbl E
ClrHome
Disp "NEED TOTAL ABOVE","0 AND FAVORABLE","FROM 0 TO TOTAL"
Goto 8
Lbl P
ClrHome
Disp "PROBABILITIES","MUST BE FROM","0 TO 1"
Goto 8
Lbl N
Disp "NOT POSSIBLE:","P(A AND B) DOES","NOT FIT THE","OTHER VALUES"

Lbl 8
Pause
Lbl 7
DelVar ʟPM
DelVar Str6
Menu("PROBABILITY","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
