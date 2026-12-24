// PrepMeCalc: Z-Score Calculator (prgmZSCORE)
// Z-scores and normal probabilities: Z from X, X from Z, area between two values,
// and X from the percent below it.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// J      chosen tool, 1 to 4
// M,S    mean and standard deviation
// X      value (J=1), Z-score (J=2), first value (J=3) or percent below (J=4)
// Y      second value (J=3)
// Z      Z-score
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("Z-SCORES","Z FROM X",2,"X FROM Z",3,"AREA BETWEEN",4,"X FROM % BELOW",5,"MAIN MENU",9,"QUIT",0)
Lbl 2
1→J
Goto 6
Lbl 3
2→J
Goto 6
Lbl 4
3→J
Goto 6
Lbl 5
4→J
Lbl 6
0→Y
ClrHome
Disp "Z=(X-MEAN)/SD"
Input "MEAN=",M
Input "SD=",S
If J=1
Input "X=",X
If J=2
Input "Z=",X
If J=3
Input "FROM X=",X
If J=3
Input "TO X=",Y
If J=4
Input "% BELOW=",X
{M,S,X,Y}→ʟPM
If max(abs(imag(ʟPM)))>0 or max(abs(ʟPM))≥1ᴇ15
Goto 7
If S≤0
Goto A
If S<1ᴇ⁻15
Goto 7
If J=4 and (X≤0 or X≥100)
Goto B
ClrHome
If J=2
Disp "X=",M+XS
If J=2
Goto 8
If J=4
Goto C
(X-M)/S→Z
If J=3
Goto D
Disp "Z=",Z
// Each tail is found directly, because 1-P loses digits.
Disp "IF NORMAL:","P(BELOW X)=",normalcdf(⁻1ᴇ99,Z),"P(ABOVE X)=",normalcdf(Z,1ᴇ99)
Goto 8

Lbl C
// Close to 0 or 100, X/100 can round to 0 or 1.
If X<1ᴇ⁻9 or X>99.999999
Goto 7
invNorm(X/100)→Z
Disp "IF NORMAL:","Z=",Z,"X=",M+ZS
Goto 8

Lbl D
(Y-M)/S→Y
Disp "Z FROM=",min(Z,Y),"Z TO=",max(Z,Y),"P(BETWEEN)=",normalcdf(min(Z,Y),max(Z,Y))
Goto 8

Lbl A
ClrHome
Disp "SD MUST BE","GREATER THAN 0"
Goto 8
Lbl B
ClrHome
Disp "% MUST BE","BETWEEN 0 AND","100"
Goto 8
Lbl 7
ClrHome
Disp "USE REAL NUMBERS","NOT TOO LARGE OR","TOO SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("Z-SCORES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
