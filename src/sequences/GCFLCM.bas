// PrepMeCalc: GCF & LCM (prgmGCFLCM)
// Greatest common factor and least common multiple of 2 to 9 whole numbers.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N    how many numbers     A  the number just entered
// G,L  GCF and LCM so far (L=0 once the LCM is too large)
// I,T  loop counter, digits being printed
// E    1 after a bad entry
// Str6 is temporary and deleted at the end.

Lbl 1
ClrHome
Disp "GCF AND LCM","HOW MANY NUMBERS"
Input "(2 TO 9)=",N
If imag(N)≠0
Goto 5
If N<2 or N>9 or fPart(N)≠0
Goto 5
0→E
0→I
Repeat I=N or E
  I+1→I
  ClrHome
  Disp "NUMBER",I
  Input "VALUE=",A
  If imag(A)≠0
  0→A
  // gcd( accepts only whole numbers from 1 to 999999999999.
  If A<1 or abs(A)-1ᴇ12≥0 or fPart(A)≠0
  Then
    1→E
  Else
    If I=1
    Then
      A→G
      A→L
    Else
      gcd(G,A)→G
      If L
      L/gcd(L,A)*A→L
      If L-1ᴇ12≥0
      0→L
    End
  End
End
If E
Goto 6

ClrHome
// Whole numbers above 10 digits only show in full as text.
For(I,1,2)
  G→T
  If I=2
  L→T
  " "→Str6
  Repeat T=0
    sub("0123456789",round(10fPart(T/10),0)+1,1)+Str6→Str6
    int(T/10)→T
  End
  sub(Str6,1,length(Str6)-1)→Str6
  If I=1
  Disp "GCF=",Str6
  If I=2 and L
  Disp "LCM=",Str6
End
If L=0
Disp "THE LCM HAS MORE","THAN 12 DIGITS"
If G=1
Disp "NO COMMON FACTOR","EXCEPT 1"
Goto 8

Lbl 5
ClrHome
Disp "ENTER A WHOLE","NUMBER FROM","2 TO 9"
Goto 8
Lbl 6
ClrHome
Disp "USE WHOLE","NUMBERS FROM","1 TO","999999999999"

Lbl 8
Pause
DelVar Str6
Menu("GCF AND LCM","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
