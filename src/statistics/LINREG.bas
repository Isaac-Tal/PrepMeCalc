// PrepMeCalc: Linear Regression (prgmLINREG)
// Line of best fit Y=AX+B, correlation R, and predictions in both directions.
// Works from the definitions, so it changes no statistics variables and needs no DiagnosticOn.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// J      1 once there is a result to predict from
// ʟPMX   X values, then their distances from the mean H
// ʟPMY   Y values, then their distances from the mean K
// N      number of points          L,M   smallest and largest X
// G      largest abs(ʟPMY)
// S,T,C  sums of squares and products: ΣX², ΣY², ΣXY of the distances
// A,B    slope and Y-intercept
// X,Y    prediction
// Temporary lists are deleted before each menu.

Lbl 1
0→J
ClrHome
Disp "LINEAR REG","TYPE {1,2,3}","OR L₁"
Input "X=",ʟPMX
Input "Y=",ʟPMY
dim(ʟPMX)→N
If N≠dim(ʟPMY)
Goto 6
If max(abs(imag(ʟPMX)))>0 or max(abs(imag(ʟPMY)))>0
Goto 7
If max(abs(ʟPMX))≥1ᴇ15 or max(abs(ʟPMY))≥1ᴇ15
Goto 7
If N<2
Goto 5
min(ʟPMX)→L
max(ʟPMX)→M
max(abs(ʟPMY))→G
sum(ʟPMX)/N→H
sum(ʟPMY)/N→K
ʟPMX-H→ʟPMX
ʟPMY-K→ʟPMY
sum(ʟPMX²)→S
// Sums this small are only rounding error: all values are equal.
If S≤N(1ᴇ⁻12max(abs(L),abs(M)))²
Goto 4
sum(ʟPMY²)→T
If T≤N(1ᴇ⁻12G)²
0→T
sum(ʟPMXʟPMY)→C
If T=0 or abs(C)≤1ᴇ⁻12sum(abs(ʟPMXʟPMY))
0→C
C/S→A
K-AH→B
If abs(B)≤1ᴇ⁻12(abs(K)+abs(AH))
0→B
ClrHome
Disp "Y=AX+B","SLOPE A=",A,"INTERCEPT B=",B
1→J
Pause
ClrHome
If T=0
Disp "R IS UNDEFINED:","ALL Y ARE EQUAL"
If T≠0
Disp "R=",C/√(S)/√(T),"R²=",(C/√(S)/√(T))²
Goto 8

Lbl 2
ClrHome
Input "X=",X
If imag(X)≠0 or abs(X)≥1ᴇ15
Goto 7
Disp "PREDICTED Y=",AX+B
If X<L or X>M
Disp "X IS OUTSIDE","THE DATA RANGE"
Goto 8

Lbl 3
ClrHome
Input "Y=",Y
If imag(Y)≠0 or abs(Y)≥1ᴇ15
Goto 7
If A=0
Goto A
(Y-B)/A→X
Disp "PREDICTED X=",X
If X<L or X>M
Disp "X IS OUTSIDE","THE DATA RANGE"
Goto 8

// A flat line has either no X or every X.
Lbl A
If Y=B
Disp "INFINITELY MANY","SOLUTIONS"
If Y≠B
Disp "NO SOLUTION"
Goto 8

Lbl 4
ClrHome
Disp "ALL X ARE EQUAL","NO SOLUTION"
Goto 8
Lbl 5
ClrHome
Disp "NEED 2 OR MORE","POINTS"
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
DelVar ʟPMY
If J
Goto P
Menu("LINEAR REG","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl P
Menu("LINEAR REG","PREDICT Y",2,"PREDICT X",3,"AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
