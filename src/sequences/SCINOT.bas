// PrepMeCalc: Scientific Notation (prgmSCINOT)
// Converts to and from scientific notation, and adds, subtracts, multiplies and divides.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// O        tool: 1 convert, 2 add, 3 subtract, 4 multiply, 5 divide
// A,B      first number, A*10^B      C,D  second number, C*10^D
// M,E      result, M*10^E            X    size of M as a power of 10
// L,S      digits of M as a whole number, and how many there are
// Str6 result in ordinary decimal form     Str7 zeros for padding
// ʟPM, Str6 and Str7 are temporary and deleted at the end.

Lbl 1
Menu("SCI NOTATION","TO SCIENTIFIC",2,"TO DECIMAL",3,"ADD",4,"SUBTRACT",5,"MULTIPLY",6,"DIVIDE",7,"QUIT",0)

Lbl 2
ClrHome
Disp "TO SCIENTIFIC"
Input "NUMBER=",M
If imag(M)≠0
Goto E
0→E
Goto N

Lbl 3
1→O
Goto A
Lbl 4
2→O
Goto A
Lbl 5
3→O
Goto A
Lbl 6
4→O
Goto A
Lbl 7
5→O
Lbl A
ClrHome
Disp "ENTER C AND E","FOR C*10^E"
Input "C=",A
Input "E=",B
1→C
0→D
If O=1
Goto B
Input "2ND C=",C
Input "2ND E=",D
Lbl B
{A,B,C,D}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto E
If fPart(B)≠0 or fPart(D)≠0 or max(abs({B,D}))>999
Goto F
{abs(A)+(A=0),abs(C)+(C=0)}→ʟPM
If max(ʟPM)≥1ᴇ25 or min(ʟPM)≤1ᴇ⁻25
Goto G
If O=5 and C=0
Goto H
AC→M
B+D→E
If O=5
Then
  A/C→M
  B-D→E
End
If O=2 or O=3
Then
  // Line both numbers up with the larger exponent. The exponent of a 0 does not matter.
  If A=0
  D→B
  If C=0
  B→D
  max(B,D)→E
  If O=3
  ⁻C→C
  A*10^(B-E)+C*10^(D-E)→M
End

// Move the point until M has one digit in front of it.
Lbl N
ClrHome
If M=0
Goto Z
int(log(abs(M)))→X
M/10^X→M
E+X→E
// log( can round to the wrong side of a whole number.
If abs(M)-1<0
Then
  10M→M
  E-1→E
End
If abs(M)-10≥0
Then
  M/10→M
  E+1→E
End

round(1ᴇ13abs(M),0)→L
While fPart(L/10)=0
  L/10→L
End
" "→Str6
Repeat L=0
  sub("0123456789",round(10fPart(L/10),0)+1,1)+Str6→Str6
  int(L/10)→L
End
length(Str6)-1→S
sub(Str6,1,S)→Str6
"0000000000000000000000000"→Str7
// Length of the decimal form, with its sign: at most 26 columns.
S+1-E→X
If E≥0
max(E+1,S+(E<S-1))→X
If X+(M<0)>26
Then
  "TOO LONG TO SHOW"→Str6
Else
  If E<⁻1
  sub(Str7,1,⁻E-1)+Str6→Str6
  If E<0
  "0."+Str6→Str6
  If E≥S
  Str6+sub(Str7,1,E-S+1)→Str6
  If E≥0 and E<S-1
  sub(Str6,1,E+1)+"."+sub(Str6,E+2,S-E-1)→Str6
  If M<0
  "⁻"+Str6→Str6
End
// 9.9999999999 would be shown as 10.
If round(abs(M),9)=10
Then
  M/abs(M)→M
  E+1→E
End
Disp "C*10^E","C=",M,"E=",E,"DECIMAL=",Str6
Goto 8
Lbl Z
Disp "RESULT=",0
Goto 8

Lbl E
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl F
ClrHome
Disp "E MUST BE WHOLE,","FROM ⁻999 TO 999"
Goto 8
Lbl G
ClrHome
Disp "C IS TOO LARGE","OR TOO SMALL"
Goto 8
Lbl H
ClrHome
Disp "CANNOT DIVIDE BY","0"

Lbl 8
Pause
DelVar ʟPM
DelVar Str6
DelVar Str7
Menu("SCI NOTATION","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
