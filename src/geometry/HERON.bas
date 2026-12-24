// PrepMeCalc: Heron's Formula (prgmHERON)
// Area of a triangle from its three sides, exact when the sides are whole numbers. Also heights.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B,C  sides      P  perimeter      K  area
// Q      16K², a whole number when the sides are
// S,N    exact area S√(N)/D, with N square-free      L,I,T  factoring
// ʟPM and Str6 are temporary and deleted at the end.

Lbl 1
ClrHome
Disp "HERON'S FORMULA","AREA FROM SIDES"
Input "SIDE A=",A
Input "SIDE B=",B
Input "SIDE C=",C
ClrHome
{A,B,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If min(ʟPM)<1ᴇ⁻20 or max(ʟPM)>1ᴇ20
Goto 7
A+B+C→P
// The longest side must be shorter than the other two together.
If P-2max(ʟPM)≤1ᴇ⁻12P
Goto 6
P(P-2A)(P-2B)(P-2C)→Q
√(Q)/4→K
Disp "SEMIPERIMETER=",P/2,"PERIMETER=",P,"AREA=",K
Pause

If max(fPart(ʟPM))>0 or Q≥1ᴇ7 or fPart(K)=0
Goto 3
1→S
1→N
Q→L
2→I
While I³≤L
  While fPart(L/I²)=0
    L/I²→L
    SI→S
  End
  If fPart(L/I)=0
  Then
    L/I→L
    NI→N
  End
  I+1→I
End
// What is left is 1, a prime, a prime squared, or two different primes.
round(√(L),0)→T
If T²=L
Then
  ST→S
Else
  NL→N
End
4/gcd(S,4)→D
SD/4→S
// Build the text from right to left, one digit at a time.
" "→Str6
If D≠1
"/"+sub("1234",D,1)→Str6
If N≠1
Then
  ")"+Str6→Str6
  Repeat N=0
    sub("0123456789",round(10fPart(N/10),0)+1,1)+Str6→Str6
    int(N/10)→N
  End
  "√("+Str6→Str6
End
If S≠1 or sub(Str6,1,1)="/"
Then
  Repeat S=0
    sub("0123456789",round(10fPart(S/10),0)+1,1)+Str6→Str6
    int(S/10)→S
  End
End
ClrHome
Disp "EXACT AREA=",Str6
Pause

Lbl 3
ClrHome
Disp "HEIGHT TO A=",2K/A,"HEIGHT TO B=",2K/B,"HEIGHT TO C=",2K/C
Goto 8

Lbl 6
Disp "NOT A TRIANGLE:","ANY TWO SIDES","MUST ADD TO MORE","THAN THE THIRD"
Goto 8
Lbl 7
Disp "SIZES MUST BE","POSITIVE (1ᴇ⁻20","TO 1ᴇ20)"

Lbl 8
Pause
DelVar ʟPM
DelVar Str6
Menu("HERON'S FORMULA","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
