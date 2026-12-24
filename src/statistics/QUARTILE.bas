// PrepMeCalc: Quartile Calculator (prgmQUARTILE)
// Five-number summary, IQR, fences and outliers of a list or a frequency table.
// Quartiles are the medians of the lower and upper halves. With an odd count, the middle
// value is in neither half. This matches 1-Var Stats on the calculator.
// Outliers lie more than 1.5 IQR below Q1 or above Q3.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// T      1 if the user types frequencies
// ʟPMX   data values               ʟPMF  how often each value occurs
// K      number of values in ʟPMX
// Q,R    first and third quartile
// L,H    low and high fence
// C      number of outliers        ʟPMO  the outliers
// Temporary lists are deleted at the end.

Lbl 1
Menu("QUARTILES","DATA LIST",2,"FREQ TABLE",3,"MAIN MENU",9,"QUIT",0)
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
If sum(ʟPMF)<2
Goto A

// Drop values that never occur: sort them to the end, then cut them off.
SortD(ʟPMF,ʟPMX)
sum(ʟPMF>0)→K
K→dim(ʟPMX)
K→dim(ʟPMF)
SortA(ʟPMX,ʟPMF)
1-Var Stats ʟPMX,ʟPMF
Q₁→Q
Q₃→R
ClrHome
Disp "MIN=",ʟPMX(1),"Q1=",Q,"MEDIAN=",Med
Pause
ClrHome
Disp "Q3=",R,"MAX=",ʟPMX(K),"IQR=",R-Q
Pause
Q-1.5(R-Q)→L
R+1.5(R-Q)→H
0→C
{0}→ʟPMO
For(I,1,K)
  If ʟPMX(I)<L or ʟPMX(I)>H
  Then
    C+1→C
    ʟPMX(I)→ʟPMO(C)
  End
End
ClrHome
Disp "LOW FENCE=",L,"HIGH FENCE=",H
If C=0
Disp "NO OUTLIERS"
If C=0
Goto 8
Disp "OUTLIERS="
// Pause with a list lets the user scroll through it.
Pause ʟPMO
Goto B

Lbl A
ClrHome
Disp "NEED 2 OR MORE","VALUES"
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
Lbl B
DelVar ʟPMX
DelVar ʟPMF
DelVar ʟPMO
Menu("QUARTILES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
