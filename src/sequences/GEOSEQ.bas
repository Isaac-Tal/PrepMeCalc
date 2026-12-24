// PrepMeCalc: Geometric Sequences (prgmGEOSEQ)
// Common ratio from three terms, nth term, position of a value, and missing terms.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,M    a known term and its position      P  position of the term to find
// R      common ratio                       Z  number of ratios that fit (1 or 2)
// C      first term                         V  term P, or the value to look for
// Q,K    A times Q is the term K places later
// B,I,N,T  other inputs and work
// ʟPM and Str6 are temporary and deleted at the end.

Lbl 1
Menu("GEOMETRIC SEQ","COMMON RATIO",2,"NTH TERM",3,"FIND N",4,"MISSING TERM",5,"QUIT",0)

Lbl 2
ClrHome
Disp "3 TERMS IN A ROW"
Input "TERM 1=",A
Input "TERM 2=",B
Input "TERM 3=",C
{A,B,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If min(abs(ʟPM))=0
Goto 5Z
If max(abs(ʟPM))≥1ᴇ25 or min(abs(ʟPM))≤1ᴇ⁻25
Goto 7
B/A→R
1→M
4→P
1→Z
"NEXT TERM="→Str6
If abs(C/B-R)≤1ᴇ⁻12*abs(R)
Goto A
ClrHome
Disp "NOT GEOMETRIC","T2/T1=",R,"T3/T2=",C/B
Goto 8

Lbl 3
ClrHome
Disp "NTH TERM","A1*R^(N-1)"
Input "A1=",A
Input "R=",R
Input "N=",P
1→M
1→B
2→N
1→Z
Goto B

Lbl 5
ClrHome
Disp "TWO KNOWN TERMS"
Input "POSITION 1=",M
Input "VALUE 1=",A
Input "POSITION 2=",N
Input "VALUE 2=",B
Input "FIND TERM N=",P
1→R
0→Z

// Checks for both tools above
Lbl B
{A,B,R}→ʟPM
If max(abs(imag(augment(ʟPM,{M,N,P}))))>0
Goto 6
If min(abs(ʟPM))=0
Goto 5Z
If max(abs(ʟPM))≥1ᴇ25 or min(abs(ʟPM))≤1ᴇ⁻25
Goto 7
{M,N,P}→ʟPM
If min(ʟPM)<1 or max(ʟPM)>99999 or max(fPart(ʟPM))>0
Goto C
"TERM N="→Str6
If Z
Goto A
N-M→K
If K=0
Goto D
B/A→Q
If K<0
1/Q→Q
abs(K)→K
fPart(K/2)=0→Z
If Q<0 and Z
Goto E
1+Z→Z
// Use the short decimal for R when it fits exactly, so 2 does not come out as 1.9999999999999.
abs(Q)^(1/K)→R
round(R,9)→T
If abs(T^K-abs(Q))≤1ᴇ⁻12*abs(Q)
T→R
If Q<0
⁻R→R

Lbl A
If max(M,P)*abs(log(abs(R)))+abs(log(abs(A)))≥99
Goto 7
For(I,1,Z)
  A/R^(M-1)→C
  CR^(P-1)→V
  ClrHome
  If Z=2
  Disp "2 RATIOS WORK"
  Disp "R=",R,"A1=",C,Str6,V
  Pause
  // Fractions whose denominators have only 2s and 3s also get an exact page.
  {R,C,V}→ʟPM
  If max(abs(ʟPM))<1000
  Then
    If max(abs(ʟPM-round(ʟPM,0)))≥1ᴇ⁻9 and max(abs(5184ʟPM-round(5184ʟPM,0)))≤1ᴇ⁻6
    Then
      ClrHome
      // Going through 5184ths removes rounding errors that could stop ►Frac.
      round(5184ʟPM,0)/5184→ʟPM
      Disp "EXACT VALUES"
      Disp "R=",ʟPM(1)►Frac
      Disp "A1=",ʟPM(2)►Frac
      Disp Str6,ʟPM(3)►Frac
      Pause
    End
  End
  ⁻R→R
End
Goto F

Lbl 4
ClrHome
Disp "FIND N"
Input "A1=",A
Input "R=",R
Input "TERM VALUE=",V
{A,R,V}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If A=0 or R=0
Goto 5Z
If max(abs(ʟPM))≥1ᴇ25 or min(abs({A,R}))≤1ᴇ⁻25 or (V≠0 and abs(V)≤1ᴇ⁻25)
Goto 7
ClrHome
If V=0
Goto G
V/A→Q
If abs(R)-1=0
Goto H
log(abs(Q))/log(abs(R))+1→N
round(N,0)→P
If P<1 or P>99999
Goto G
// A whole value must match exactly. A decimal may be copied from a 10-digit screen.
If abs(R^(P-1)-Q)>abs(Q)*min(1ᴇ⁻12+1ᴇ⁻9(fPart(V)≠0),abs(abs(R)-1)/1000)
Goto G
Disp "N=",P
Goto 8
Lbl G
Disp "NO SOLUTION","NOT A TERM"
If V≠0 and R>0
Then
  If Q>0
  Disp "THE FORMULA","GIVES N=",N
End
Goto 8
// R is 1 or ⁻1, so the terms repeat forever or never match.
Lbl H
If Q-1=0 or Q-R=0
Disp "INFINITELY MANY","SOLUTIONS"
If Q-1≠0 and Q-R≠0
Disp "NO SOLUTION"
If R<0 and Q-1=0
Disp "EVERY ODD N"
If R<0 and Q+1=0
Disp "EVERY EVEN N"
Goto 8

Lbl C
ClrHome
Disp "POSITIONS MUST","BE WHOLE, FROM","1 TO 99999"
Goto 8
Lbl D
ClrHome
Disp "POSITIONS MUST","BE DIFFERENT"
Goto 8
Lbl E
ClrHome
Disp "NO SOLUTION","THE RATIO IS NOT","A REAL NUMBER"
Goto 8
Lbl 5Z
ClrHome
Disp "TERMS AND RATIO","CANNOT BE 0"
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
Lbl F
DelVar ʟPM
DelVar Str6
Menu("GEOMETRIC SEQ","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
