// PrepMeCalc: Standard Deviation (prgmSTDDEV)
// Sample and population standard deviation and variance of a list or a frequency table.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// T      1 if the user types frequencies
// ʟPMX   data values               ʟPMF  how often each value occurs
// N      number of data values     M     mean
// S      sum of squared distances from the mean
// Temporary lists are deleted at the end.

Lbl 1
Menu("STD DEVIATION","DATA LIST",2,"FREQ TABLE",3,"MAIN MENU",9,"QUIT",0)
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

sum(ʟPMF)→N
sum(ʟPMXʟPMF)/N→M
// Squaring distances from the mean keeps more digits than ΣX²-(ΣX)²/N.
sum((ʟPMX-M)²ʟPMF)→S
// Equal values can leave a tiny rounding error.
If S≤N(1ᴇ⁻12max(abs(ʟPMX)))²
0→S
ClrHome
Disp "MEAN=",M,"COUNT=",N
Pause
ClrHome
If N=1
Disp "SAMPLE SD NEEDS","2 OR MORE VALUES"
If N>1
Disp "SAMPLE SD (SX)=",√(S/(N-1)),"SAMPLE VARIANCE=",S/(N-1)
Pause
ClrHome
Disp "POPULATION SD=",√(S/N),"POPULATION VAR=",S/N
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
Menu("STD DEVIATION","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
