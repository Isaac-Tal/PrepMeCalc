// PrepMeCalc: Factoring Toolkit (prgmFACTOR)
// Lists the factor pairs of a whole number and factors AX²+BX+C over the integers.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N      number whose factors are listed   J  pairs found
// A,B,C  coefficients, divided by the common factor G so that A>0
// D      discriminant                      T  its square root
// U,V    current factor is VX+U
// H,I,K,L are working values. Str6 to Str8 are temporary and deleted at the end.

Lbl 1
ClrHome
Menu("FACTORING","FACTOR PAIRS",2,"AX²+BX+C",3)
Lbl 2
Disp "FACTOR PAIRS"
Input "NUMBER=",N
If imag(N)≠0
Goto 6
If fPart(N)≠0
Goto 6
If N=0
Goto 5
If abs(N)>1ᴇ6
Goto 7
N→H
abs(N)→N
0→J
ClrHome
Disp "PAIRS {A B}"
int(√(N))→L
For(I,1,L)
  If fPart(N/I)=0
  Then
    If J>0 and fPart(J/5)=0
    Then
      Pause
      ClrHome
      Disp "MORE PAIRS"
    End
    J+1→J
    Disp {I,N/I}
  End
End
Pause
ClrHome
Disp "PAIRS=",J
If H<0
Disp "ONE NUMBER IN","EACH PAIR MUST","BE NEGATIVE"
If H>0
Disp "BOTH CAN ALSO BE","NEGATIVE"
Goto 8

Lbl 3
Disp "AX²+BX+C"
Input "A=",A
Input "B=",B
Input "C=",C
If max(abs(imag({A,B,C})))>0
Goto 6
If max(abs(fPart({A,B,C})))>0
Goto 6
If A=0
Goto 4
If max(abs({A,B,C}))>1ᴇ6
Goto 7
abs(A)→G
If B≠0
gcd(G,abs(B))→G
If C≠0
gcd(G,abs(C))→G
If A<0
⁻G→G
A/G→A
B/G→B
C/G→C
B²-4AC→D
0→T
If D>0
round(√(D),0)→T
ClrHome
If G≠1
Disp "OUTSIDE=",G
If T²-D≠0
Goto A

// Roots are (⁻B±T)/(2A), so the factors are 2AX+B∓T divided by their common factors.
Disp "FACTORS="
For(K,1,2)
  B-T→U
  If K=2
  B+T→U
  2A→V
  If U≠0
  gcd(V,abs(U))→V
  U/V→U
  2A/V→V
  If U=0
  1→V
  "X"→Str7
  For(I,1,2)
    V→L
    If I=2
    abs(U)→L
    " "→Str6
    Repeat L=0
      sub("0123456789",round(10fPart(L/10),0)+1,1)+Str6→Str6
      int(L/10)→L
    End
    sub(Str6,1,length(Str6)-1)→Str6
    If I=1 and V≠1
    Str6+Str7→Str7
    If I=2 and U>0
    Str7+"+"+Str6→Str7
    If I=2 and U<0
    Str7+"-"+Str6→Str7
  End
  If U≠0
  "("+Str7+")"→Str7
  Disp Str7
End
Goto 8

Lbl A
Disp "NOT FACTORABLE","OVER INTEGERS"
If abs(G)=1
Goto 8
Pause
ClrHome
Disp "LEFT INSIDE","A=",A,"B=",B,"C=",C
Goto 8

Lbl 4
ClrHome
Disp "A CANNOT BE 0"
Goto 8
Lbl 5
ClrHome
Disp "EVERY NUMBER IS","A FACTOR OF 0"
Goto 8
Lbl 6
ClrHome
Disp "USE REAL WHOLE","NUMBERS"
Goto 8
Lbl 7
ClrHome
Disp "USE NUMBERS UP","TO 1000000"

Lbl 8
Pause
DelVar Str6
DelVar Str7
Menu("FACTORING","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
