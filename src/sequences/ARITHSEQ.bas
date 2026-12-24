// PrepMeCalc: Arithmetic Sequences (prgmARITHSEQ)
// Common difference from three terms, nth term, position of a value, and missing terms.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,M    a known term and its position      P  position of the term to find
// U,W    difference D=U/W, kept as a fraction so that thirds do not leave rounding errors
// C      first term                         V  term P, or the value to look for
// B,E,N  other inputs and results
// ʟPM and Str6 are temporary and deleted at the end.

Lbl 1
Menu("ARITHMETIC SEQ","COMMON DIFF",2,"NTH TERM",3,"FIND N",4,"MISSING TERM",5,"QUIT",0)

Lbl 2
ClrHome
Disp "3 TERMS IN A ROW"
Input "TERM 1=",A
Input "TERM 2=",B
Input "TERM 3=",C
{A,B,C}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If max(abs(ʟPM))≥1ᴇ25
Goto 7
C-A→U
2→W
1→M
4→P
"NEXT TERM="→Str6
If abs(A+C-2B)≤1ᴇ⁻12*max(abs(ʟPM))
Goto A
ClrHome
Disp "NOT ARITHMETIC","T2-T1=",B-A,"T3-T2=",C-B
Goto 8

Lbl 3
ClrHome
Disp "NTH TERM","A1+(N-1)D"
Input "A1=",A
Input "D=",U
Input "N=",P
1→W
1→M
0→B
2→N
Goto B

Lbl 5
ClrHome
Disp "TWO KNOWN TERMS"
Input "POSITION 1=",M
Input "VALUE 1=",A
Input "POSITION 2=",N
Input "VALUE 2=",B
Input "FIND TERM N=",P
0→U
0→W

// Checks for both tools above
Lbl B
{A,B,U,M,N,P}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If max(abs(ʟPM))≥1ᴇ25
Goto 7
{M,N,P}→ʟPM
If min(ʟPM)<1 or max(fPart(ʟPM))>0
Goto C
"TERM N="→Str6
If W=1
Goto A
B-A→U
N-M→W
If W≠0
Goto A
ClrHome
Disp "POSITIONS MUST","BE DIFFERENT"
Goto 8

// Results. A sum that is tiny next to its parts is only rounding error.
Lbl A
AW-(M-1)U→C
If abs(C)≤1ᴇ⁻12*abs(AW)
0→C
AW+(P-M)U→V
If abs(V)≤1ᴇ⁻12*abs(AW)
0→V
C/W→C
V/W→V
U/W→D
ClrHome
Disp "D=",D,"A1=",C,Str6,V
// Fractions with small denominators also get an exact page.
{D,C,V}→ʟPM
If max(abs(ʟPM))≥1000
Goto 8
If max(abs(ʟPM-round(ʟPM,0)))<1ᴇ⁻9 or max(abs(5040ʟPM-round(5040ʟPM,0)))>1ᴇ⁻6
Goto 8
Pause
ClrHome
// Going through 5040ths removes rounding errors that could stop ►Frac.
round(5040ʟPM,0)/5040→ʟPM
Disp "EXACT VALUES"
Disp "D=",ʟPM(1)►Frac
Disp "A1=",ʟPM(2)►Frac
Disp Str6,ʟPM(3)►Frac
Goto 8

Lbl 4
ClrHome
Disp "FIND N"
Input "A1=",A
Input "D=",D
Input "TERM VALUE=",V
{A,D,V}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
If max(abs(ʟPM))≥1ᴇ25 or (D≠0 and abs(D)≤1ᴇ⁻25)
Goto 7
ClrHome
If D=0
Goto D
(V-A)/D+1→N
round(N,0)→P
If P≥1 and abs((P-1)D-(V-A))≤1ᴇ⁻13*(abs(V)+abs(A))
Goto E
Disp "NO SOLUTION","NOT A TERM. THE","FORMULA GIVES","N=",N
Goto 8
Lbl E
Disp "N=",P
Goto 8
Lbl D
Disp "D=0, SO EVERY","TERM IS A1"
If V-A=0
Disp "INFINITELY MANY","SOLUTIONS"
If V-A≠0
Disp "NO SOLUTION"
Goto 8

Lbl C
ClrHome
Disp "POSITIONS MUST","BE WHOLE NUMBERS","FROM 1 UP"
Goto 8
Lbl 6
ClrHome
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
DelVar Str6
Menu("ARITHMETIC SEQ","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
