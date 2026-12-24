// PrepMeCalc: Combined Mean (prgmCOMBMEAN)
// Combines group means, finds the mean of a missing group, and updates a mean when
// values are added or removed.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// J      1 to add values, ⁻1 to remove them
// ʟPMX   group means, or the values added or removed
// ʟPMN   group sizes
// M,N    mean and size of the whole group (or before the change)
// A,B    mean and size of the known group
// C      size of the result        D     sum of the result
// ʟPM and the other temporary lists are deleted at the end.

Lbl 1
Menu("COMBINED MEAN","COMBINE GROUPS",2,"MISSING GROUP",3,"ADD VALUES",4,"REMOVE VALUES",5,"MAIN MENU",9,"QUIT",0)
Lbl 2
ClrHome
Disp "ONE PER GROUP","TYPE {80,90}","OR L₁"
Input "MEANS=",ʟPMX
Input "SIZES=",ʟPMN
If dim(ʟPMX)≠dim(ʟPMN)
Goto 6
If max(abs(imag(ʟPMX)))>0 or max(abs(ʟPMX))≥1ᴇ15
Goto 7
If max(abs(imag(ʟPMN)))>0
Goto A
If min(ʟPMN)<1 or max(ʟPMN)≥1ᴇ10 or max(fPart(ʟPMN))>0
Goto A
sum(ʟPMN)→C
sum(ʟPMXʟPMN)→D
ClrHome
Disp "COMBINED MEAN=",D/C,"TOTAL SIZE=",C,"TOTAL SUM=",D
Goto 8

Lbl 3
ClrHome
Input "MEAN OF ALL=",M
Input "SIZE OF ALL=",N
Input "KNOWN MEAN=",A
Input "KNOWN SIZE=",B
{M,A}→ʟPMX
{N,B}→ʟPMN
If max(abs(imag(ʟPMX)))>0 or max(abs(ʟPMX))≥1ᴇ15
Goto 7
If max(abs(imag(ʟPMN)))>0
Goto A
If min(ʟPMN)<1 or max(ʟPMN)≥1ᴇ10 or max(fPart(ʟPMN))>0
Goto A
N-B→C
If C≤0
Goto B
MN-AB→D
// A difference this small is only rounding error.
If abs(D)≤1ᴇ⁻12(abs(MN)+abs(AB))
0→D
ClrHome
Disp "MISSING MEAN=",D/C,"MISSING SIZE=",C,"MISSING SUM=",D
Goto 8

Lbl 4
1→J
Goto C
Lbl 5
⁻1→J
Lbl C
ClrHome
Input "OLD MEAN=",M
Input "OLD SIZE=",N
Disp "TYPE {70,85}","OR L₁"
Input "VALUES=",ʟPMX
If max(abs(imag(ʟPMX)))>0 or max(abs(ʟPMX))≥1ᴇ15
Goto 7
If imag(M)≠0 or abs(M)≥1ᴇ15
Goto 7
If imag(N)≠0
Goto A
If N<1 or N≥1ᴇ10 or fPart(N)≠0
Goto A
N+Jdim(ʟPMX)→C
If C≤0
Goto B
MN+Jsum(ʟPMX)→D
If abs(D)≤1ᴇ⁻12(abs(MN)+sum(abs(ʟPMX)))
0→D
ClrHome
Disp "NEW MEAN=",D/C,"NEW SIZE=",C,"NEW SUM=",D
Goto 8

Lbl A
ClrHome
Disp "SIZES MUST BE","WHOLE NUMBERS","FROM 1 UP"
Goto 8
Lbl B
ClrHome
Disp "THE WHOLE GROUP","MUST BE LARGER","THAN THE PART"
Goto 8
Lbl 6
ClrHome
Disp "LISTS NEED THE","SAME LENGTH"
Goto 8
Lbl 7
ClrHome
Disp "USE REAL NUMBERS","NOT TOO LARGE OR","TOO SMALL"

Lbl 8
Pause
DelVar ʟPMX
DelVar ʟPMN
Menu("COMBINED MEAN","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
