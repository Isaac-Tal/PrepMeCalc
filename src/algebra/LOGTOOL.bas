// PrepMeCalc: Logarithm Toolkit (prgmLOGTOOL)
// Uses Y=LOG base B of X: finds Y, X or B, and combines two logs with the same base.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// B,X,Y  base, number and logarithm
// P,Q    multipliers, and M,N numbers, in P*LOG(M)+Q*LOG(N)
// T      size check, a power of 10

Lbl 1
ClrHome
Menu("LOGARITHMS","FIND LOG B(X)",2,"FIND X",3,"FIND BASE B",4,"LOG AND LN",5,"COMBINE LOGS",6)
Lbl 2
Disp "Y=LOG BASE B (X)"
Input "BASE B=",B
Input "X=",X
If max(abs(imag({B,X})))>0
Goto A
If B≤0 or B-1=0
Goto B
If X≤0
Goto C
ClrHome
ln(X)/ln(B)→Y
Disp "LOG=",Y,"LN(X)=",ln(X),"LN(B)=",ln(B)
Disp "LN(X)/LN(B)"
Goto 8

Lbl 3
Disp "Y=LOG BASE B (X)"
Input "BASE B=",B
Input "Y=",Y
If max(abs(imag({B,Y})))>0
Goto A
If B≤0 or B-1=0
Goto B
If abs(Y)>1ᴇ9
Goto D
If abs(Y*log(B))>98
Goto D
ClrHome
Disp "X=",B^Y
Goto 8

Lbl 4
Disp "Y=LOG BASE B (X)"
Input "X=",X
Input "Y=",Y
If max(abs(imag({X,Y})))>0
Goto A
If X≤0
Goto C
ClrHome
// Y=0 means X=1, and then every base works. X=1 with another Y would need base 1.
If Y=0 and X-1=0
Goto 7
If Y=0 or X-1=0
Goto E
If abs(Y)<1ᴇ⁻9
Goto D
If abs(log(X)/Y)>98
Goto D
Disp "BASE B=",X^(1/Y)
Goto 8

Lbl 5
Disp "LOG AND LN"
Input "X=",X
If imag(X)≠0
Goto A
If X≤0
Goto C
ClrHome
Disp "LOG(X)=",log(X),"LN(X)=",ln(X)
Goto 8

Lbl 6
Disp "P*LOG(M)+","Q*LOG(N), BASE B"
Input "BASE B=",B
Input "P=",P
Input "M=",M
Input "Q=",Q
Input "N=",N
If max(abs(imag({B,P,M,Q,N})))>0
Goto A
If B≤0 or B-1=0
Goto B
If min({M,N})≤0
Goto C
If max(abs({P,Q}))>1ᴇ9
Goto D
P*log(M)+Q*log(N)→T
If max(abs({T,P*log(M),Q*log(N)}))>98
Goto D
ClrHome
Disp "ONE LOG, SAME","BASE, OF M^P*N^Q","M^P*N^Q=",M^P*N^Q,"VALUE=",T/log(B)
Goto 8

Lbl 7
Disp "INFINITELY MANY","SOLUTIONS"
Goto 8
Lbl E
Disp "NO SOLUTION"
Goto 8
Lbl A
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl B
ClrHome
Disp "THE BASE MUST BE","POSITIVE AND","NOT EQUAL TO 1"
Goto 8
Lbl C
ClrHome
Disp "LOGS NEED A","NUMBER GREATER","THAN 0"
Goto 8
Lbl D
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
Menu("LOGARITHMS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
