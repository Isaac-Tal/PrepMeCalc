// PrepMeCalc: Divisors Calculator (prgmDIVISORS)
// Lists, counts and adds the positive divisors of a whole number from 1 to 99999999.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N      the number               M  what is left to factor
// ʟPMC   divisors tried at once   K  smallest divisor in ʟPMC (0 for 2,3,5)
// ʟPMD   all divisors so far      ʟPMT  the newest ones
// P,I    current prime, loop counter
// The lists are temporary and deleted at the end.
// The limit keeps ʟPMD at 768 numbers or fewer; a list holds at most 999.

Lbl 1
ClrHome
Disp "DIVISORS"
Input "N=",N
If imag(N)≠0
Goto 6
If N<1 or N≥1ᴇ8 or fPart(N)≠0
Goto 6
Disp "WORKING..."
N→M
{1}→ʟPMD
{2,3,5}→ʟPMC
0→K
// The search for primes works as in prgmPRIMEFAC.
Repeat K²>M
  While min(fPart(M/ʟPMC))=0
    min(ʟPMC+1ᴇ9(fPart(M/ʟPMC)≠0))→P
    // Each time P divides M, multiply the newest divisors by P and add them.
    ʟPMD→ʟPMT
    Repeat fPart(M/P)≠0
      M/P→M
      PʟPMT→ʟPMT
      augment(ʟPMD,ʟPMT)→ʟPMD
    End
  End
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
augment(ʟPMD,MʟPMD)→ʟPMD
SortA(ʟPMD)

ClrHome
Disp "HOW MANY=",dim(ʟPMD),"SUM=",sum(ʟPMD),"SUM WITHOUT N=",sum(ʟPMD)-N
If dim(ʟPMD)=2
Disp "N IS PRIME"
Pause
ClrHome
Disp "ALL DIVISORS","(ARROWS SCROLL)"
Pause ʟPMD
Goto 7

Lbl 6
ClrHome
Disp "USE A WHOLE","NUMBER FROM 1 TO","99999999"
Pause
Lbl 7
DelVar ʟPMC
DelVar ʟPMD
DelVar ʟPMT
Menu("DIVISORS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
