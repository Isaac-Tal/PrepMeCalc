// PrepMeCalc: Prime Factorization (prgmPRIMEFAC)
// Prime factors with exponents, for whole numbers from 2 to 9999999999.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N      the number               M  what is left to factor
// ʟPMC   divisors tried at once   K  smallest divisor in ʟPMC (0 for 2,3,5)
// ʟPMP   primes found             ʟPME  their exponents
// P,E    current prime, exponent  I,J,L  loop counters and digits
// Str6 number as text   Str7 one factor   Str8 one line of the answer
// The lists and strings are temporary and deleted at the end.

Lbl 1
ClrHome
Disp "PRIME FACTORS"
Input "N=",N
If imag(N)≠0
Goto 6
If N<2 or N≥1ᴇ10 or fPart(N)≠0
Goto 6
Disp "WORKING..."
N→M
0→dim(ʟPMP)
0→dim(ʟPME)
{2,3,5}→ʟPMC
0→K
// Dividing by a whole list at once is much faster than a loop.
Repeat K²>M
  While min(fPart(M/ʟPMC))=0
    // The smallest divisor in the list is prime, because smaller primes are already gone.
    min(ʟPMC+1ᴇ9(fPart(M/ʟPMC)≠0))→P
    0→E
    Repeat fPart(M/P)≠0
      M/P→M
      E+1→E
    End
    P→ʟPMP(1+dim(ʟPMP))
    E→ʟPME(1+dim(ʟPME))
  End
  // Next: 128 numbers that 2, 3 and 5 do not divide, covering a span of 480.
  If K
  Then
    ʟPMC+480→ʟPMC
  Else
    {7,11,13,17,19,23,29,31}→ʟPMC
    For(I,0,3)
      augment(ʟPMC,ʟPMC+30*2^I)→ʟPMC
    End
  End
  ʟPMC(1)→K
End
If M>1
Then
  M→ʟPMP(1+dim(ʟPMP))
  1→ʟPME(1+dim(ʟPME))
End

ClrHome
Disp "N=",N
If ʟPMP(1)-N=0
Goto P
Disp "FACTORS:"
For(I,1,dim(ʟPMP))
  For(J,1,1+(ʟPME(I)>1))
    ʟPMP(I)→L
    If J=2
    ʟPME(I)→L
    " "→Str6
    Repeat L=0
      sub("0123456789",round(10fPart(L/10),0)+1,1)+Str6→Str6
      int(L/10)→L
    End
    sub(Str6,1,length(Str6)-1)→Str6
    If J=2
    Str7+"^"+Str6→Str7
    If J=1
    Str6→Str7
  End
  // Start a new line before a factor that would not fit in 16 columns.
  If I=1
  Then
    Str7→Str8
  Else
    Str8+"*"→Str8
    If length(Str8)+length(Str7)>15
    Then
      Disp Str8
      Str7→Str8
    Else
      Str8+Str7→Str8
    End
  End
End
Disp Str8
Goto 8

Lbl P
Disp "N IS PRIME"
Goto 8
Lbl 6
ClrHome
Disp "USE A WHOLE","NUMBER FROM 2 TO","9999999999"

Lbl 8
Pause
DelVar ʟPMC
DelVar ʟPMP
DelVar ʟPME
DelVar Str6
DelVar Str7
DelVar Str8
Menu("PRIME FACTORS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
