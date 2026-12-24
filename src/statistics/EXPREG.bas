// PrepMeCalc: Exponential Regression (prgmEXPREG)
// Exponential model Y=A*B^X, correlation R, and predictions in both directions.
// Fits a line to ln(Y), as ExpReg does. R is the correlation of X and ln(Y).
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// J      1 once there is a result to predict from
// ʟPMX   X values, then their distances from the mean H
// ʟPMY   ln(Y), then their distances from the mean K
// N      number of points          L,M   smallest and largest X
// G      largest abs(ʟPMY)
// S,T,C  sums of squares and products: ΣX², ΣY², ΣXY of the distances
// D,E    slope and intercept of the line for ln(Y), so B=𝑒^(D) and A=𝑒^(E)
// X,Y    prediction
// Temporary lists are deleted before each menu.

Lbl 1
0→J
ClrHome
Disp "EXPONENTIAL REG","TYPE {1,2,3}","OR L₁"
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
If min(ʟPMY)≤0
Goto B
ln(ʟPMY)→ʟPMY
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
C/S→D
K-DH→E
If abs(E)≤1ᴇ⁻12(abs(K)+abs(DH))
0→E
// 𝑒^( overflows near 230.
If max(abs(D),abs(E))>220
Goto C
ClrHome
Disp "Y=A*B^X","A=",𝑒^(E),"B=",𝑒^(D)
Pause
ClrHome
Disp "GROWTH PER X (%)",100(𝑒^(D)-1)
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
If abs(DX+E)>220
Goto 7
Disp "PREDICTED Y=",𝑒^(DX+E)
If X<L or X>M
Disp "X IS OUTSIDE","THE DATA RANGE"
Goto 8

Lbl 3
ClrHome
Input "Y=",Y
If imag(Y)≠0 or abs(Y)≥1ᴇ15
Goto 7
// The model is never 0 or negative.
If Y≤0
Goto D
If D=0
Goto A
(ln(Y)-E)/D→X
Disp "PREDICTED X=",X
If X<L or X>M
Disp "X IS OUTSIDE","THE DATA RANGE"
Goto 8

// B=1 gives a constant: either no X or every X.
Lbl A
If Y≠𝑒^(E)
Goto D
Disp "INFINITELY MANY","SOLUTIONS"
Goto 8
Lbl D
Disp "NO SOLUTION"
Goto 8

Lbl B
ClrHome
Disp "EVERY Y MUST BE","GREATER THAN 0"
Goto 8
Lbl C
ClrHome
Disp "A OR B IS OUT OF","RANGE. FOR YEARS","COUNT X FROM THE","FIRST YEAR"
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
Menu("EXPONENTIAL REG","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl P
Menu("EXPONENTIAL REG","PREDICT Y",2,"PREDICT X",3,"AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
