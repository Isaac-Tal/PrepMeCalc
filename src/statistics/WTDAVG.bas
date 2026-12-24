// PrepMeCalc: Weighted Average (prgmWTDAVG)
// Weighted mean, the value needed to reach a target mean, or the weight a value must have.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// J      0 weighted mean, 1 missing value, 2 missing weight
// ʟPMX   values                    ʟPMW  weights
// S      sum of the weights        P     sum of value times weight
// T      target mean               V     weight (J=1) or value (J=2) of the missing item
// D      TS-P, what the missing item must make up
// ʟPM and the other temporary lists are deleted at the end.

Lbl 1
Menu("WEIGHTED AVERAGE","WEIGHTED MEAN",2,"MISSING VALUE",3,"MISSING WEIGHT",4,"MAIN MENU",9,"QUIT",0)
Lbl 2
0→J
Goto 5
Lbl 3
1→J
Goto 5
Lbl 4
2→J
Lbl 5
ClrHome
If J
Disp "KNOWN ITEMS:"
Disp "TYPE {90,75}","OR L₁"
Input "VALUES=",ʟPMX
Input "WEIGHTS=",ʟPMW
If dim(ʟPMX)≠dim(ʟPMW)
Goto 6
If max(abs(imag(ʟPMX)))>0 or max(abs(imag(ʟPMW)))>0
Goto 7
If max(abs(ʟPMX))≥1ᴇ15 or max(abs(ʟPMW))≥1ᴇ15
Goto 7
If min(ʟPMW)<0 or max(ʟPMW)=0
Goto A
sum(ʟPMW)→S
sum(ʟPMXʟPMW)→P
ClrHome
If J
Goto B
Disp "WEIGHTED MEAN=",P/S,"TOTAL WEIGHT=",S
Goto 8

Lbl B
Disp "MEAN SO FAR=",P/S
Input "TARGET MEAN=",T
If J=1
Input "NEW WEIGHT=",V
If J=2
Input "NEW VALUE=",V
{T,V}→ʟPM
If max(abs(imag(ʟPM)))>0 or max(abs(ʟPM))≥1ᴇ15
Goto 7
// A difference this small is only rounding error.
TS-P→D
If abs(D)≤1ᴇ⁻12(abs(TS)+sum(abs(ʟPMXʟPMW)))
0→D
ClrHome
If J=2
Goto C
If V≤0
Goto A
If V<1ᴇ⁻15
Goto 7
Disp "MISSING VALUE=",T+D/V
Goto 8

// (P+VW)/(S+W)=T, so W=D/(V-T)
Lbl C
V-T→E
If abs(E)≤1ᴇ⁻12(abs(V)+abs(T))+1ᴇ⁻30
0→E
If E=0 and D=0
Disp "INFINITELY MANY","SOLUTIONS"
If E=0 and D=0
Goto 8
If DE<0 or E=0
Goto D
Disp "MISSING WEIGHT=",D/E
Goto 8
Lbl D
Disp "NO SOLUTION","TARGET MUST BE","BETWEEN MEAN SO","FAR AND NEW ONE"
Goto 8

Lbl A
ClrHome
Disp "WEIGHTS MUST BE","POSITIVE"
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
DelVar ʟPM
DelVar ʟPMX
DelVar ʟPMW
Menu("WEIGHTED AVERAGE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
