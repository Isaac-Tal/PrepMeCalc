// PrepMeCalc: Descriptive Statistics (prgmDESCSTAT)
// Mean, median, mode, range, minimum, maximum, sum and count of a list or a frequency table.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// T      1 if the user types frequencies
// ʟPMX   data values               ʟPMF  how often each value occurs
// N      number of data values     S     their sum
// K      number of different values
// M      highest frequency         C     how many values have it
// ʟPMM   the modes
// Temporary lists are deleted at the end.

Lbl 1
Menu("MEAN/MEDIAN/MODE","DATA LIST",2,"FREQ TABLE",3,"MAIN MENU",9,"QUIT",0)
Lbl 2
0→T
Goto 4
Lbl 3
1→T
Lbl 4
ClrHome
Disp "TYPE {3,5,8}","OR L₁"
Input "DATA=",ʟPMX
If T
Input "FREQ=",ʟPMF
// A plain list is a table where every frequency is 1.
If T=0
1+0ʟPMX→ʟPMF
If dim(ʟPMX)≠dim(ʟPMF)
Goto 6
If max(abs(imag(ʟPMX)))>0 or max(abs(ʟPMX))≥1ᴇ15
Goto 7
If max(abs(imag(ʟPMF)))>0
Goto 5
If min(ʟPMF)<0 or max(ʟPMF)=0 or max(ʟPMF)>9999 or max(fPart(ʟPMF))>0
Goto 5

// Drop values that never occur: sort them to the end, then cut them off.
SortD(ʟPMF,ʟPMX)
sum(ʟPMF>0)→K
K→dim(ʟPMX)
K→dim(ʟPMF)
SortA(ʟPMX,ʟPMF)

// Merge equal values. K is the last merged position.
dim(ʟPMX)→N
1→K
For(I,2,N)
  If ʟPMX(I)-ʟPMX(K)=0
  Then
    ʟPMF(K)+ʟPMF(I)→ʟPMF(K)
  Else
    K+1→K
    ʟPMX(I)→ʟPMX(K)
    ʟPMF(I)→ʟPMF(K)
  End
End
K→dim(ʟPMX)
K→dim(ʟPMF)
sum(ʟPMF)→N
sum(ʟPMXʟPMF)→S
max(ʟPMF)→M

ClrHome
Disp "MEAN=",S/N,"MEDIAN=",median(ʟPMX,ʟPMF)
// If every value is equally common, there is no mode.
0→C
{0}→ʟPMM
If K=1 or min(ʟPMF)<M
Then
  For(I,1,K)
    If ʟPMF(I)=M
    Then
      C+1→C
      ʟPMX(I)→ʟPMM(C)
    End
  End
End
If C=0
Disp "NO MODE"
If C=1
Disp "MODE=",ʟPMM(1)
If C<2
Pause
If C>1
Then
  // Pause with a list lets the user scroll through it.
  Disp "MODES="
  Pause ʟPMM
End
ClrHome
Disp "RANGE=",ʟPMX(K)-ʟPMX(1),"MIN=",ʟPMX(1),"MAX=",ʟPMX(K)
Pause
ClrHome
Disp "SUM=",S,"COUNT=",N
// Limits keep the fraction within what ►Frac can find.
If max(abs(fPart(ʟPMX)))=0 and fPart(S/N)≠0 and abs(S)<1ᴇ6 and N<1000
Disp "EXACT MEAN=",S/N►Frac
Goto 8

Lbl 5
ClrHome
Disp "FREQ MUST BE","WHOLE, 0 TO 9999","AND NOT ALL 0"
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
DelVar ʟPMF
DelVar ʟPMM
Menu("MEAN/MEDIAN/MODE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
