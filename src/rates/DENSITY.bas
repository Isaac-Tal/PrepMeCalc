// PrepMeCalc: Density Solver (prgmDENSITY)
// Solves density=mass/volume for any one of the three.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z      unknown: 1 density, 2 mass, 3 volume
// M,V,R  mass, volume, density
// X=N/D  the answer        G  common factor for the exact form
// ʟPM is temporary and deleted at the end.

Lbl 1
Menu("DENSITY","DENSITY",A,"MASS",B,"VOLUME",C,"MAIN MENU",9)
Lbl A
1→Z
Goto 2
Lbl B
2→Z
Goto 2
Lbl C
3→Z

Lbl 2
ClrHome
1→M
1→V
1→R
Disp "DENSITY=M/V","MATCH THE UNITS"
If Z≠2
Input "MASS=",M
If Z≠3
Input "VOLUME=",V
If Z≠1
Input "DENSITY=",R
ClrHome
{M,V,R}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 6
// Outside this range, a product or quotient could overflow.
If max(abs(ʟPM))≥1ᴇ30 or min(abs(ʟPM)+(ʟPM=0))≤1ᴇ⁻30
Goto 7
If min(ʟPM)≤0
Goto 5
M→N
V→D
If Z=2
Then
  RV→N
  1→D
End
If Z=3
R→D
N/D→X
If Z=1
Disp "DENSITY=",X
If Z=2
Disp "MASS=",X
If Z=3
Disp "VOLUME=",X

// Exact form of X=N/D: only if the decimal does not end and the fraction is small.
If fPart(1ᴇ6X)=0
Goto 8
1000abs(N)→N
1000abs(D)→D
If max(fPart({N,D}))>0 or max(N,D)≥1ᴇ12
Goto 8
gcd(N,D)→G
If D/G≥1ᴇ4 or N/G≥1ᴇ5
Goto 8
Pause
ClrHome
Disp "EXACT ANSWER=",X►Frac
Goto 8
Lbl 5
Disp "MUST BE ABOVE 0"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
Menu("DENSITY","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
