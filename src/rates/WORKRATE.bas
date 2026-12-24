// PrepMeCalc: Combined Work (prgmWORKRATE)
// Finds how long several workers need together, or how long one of them needs alone.
// A negative time is something that undoes the work, such as a drain.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z      1 time together, 2 one worker's time
// C      time together (Z=2)       T  time just entered
// S      sum of the rates 1/T      R  rate that answers the question
// I      number of workers entered      M  largest single rate
// J      1 while every time is a whole number, L their common multiple
// E      input problem: 1 not real, 2 too large or small
// X=N/D  the answer        G  common factor for the exact form

Lbl 1
Menu("COMBINED WORK","TIME TOGETHER",A,"ONE WORKER",B,"MAIN MENU",9)
Lbl A
1→Z
Goto 2
Lbl B
2→Z

Lbl 2
ClrHome
1→C
If Z=2
Disp "TIME WHEN ALL","WORK TOGETHER"
If Z=2
Input "TOGETHER=",C
ClrHome
If imag(C)≠0
Goto 6
If C≤0
Goto 5
If C≥1ᴇ12 or C≤1ᴇ⁻12
Goto 7
0→S
0→I
0→E
1/C→M
If Z=1
0→M
1→J
1→L
C→T
Repeat T=0 or E
  // The first pass only includes C in the common multiple.
  If J and fPart(T)=0 and abs(T)<1ᴇ6
  Then
    lcm(L,abs(T))→L
    L<1ᴇ6→J
  Else
    0→J
  End
  ClrHome
  If Z=1
  Disp "EACH TIME ALONE"
  If Z=2
  Disp "KNOWN WORKERS"
  Disp "⁻ FOR A DRAIN","0 TO FINISH","WORKER",I+1
  Input "TIME=",T
  imag(T)≠0→E
  real(T)→T
  If abs(T)≥1ᴇ12 or abs(T)≤1ᴇ⁻12 and T≠0
  2→E
  If T≠0 and E=0
  Then
    I+1→I
    S+1/T→S
    max(M,abs(1/T))→M
  End
End
ClrHome
If E=1
Goto 6
If E=2
Goto 7
If I=0
Disp "ENTER AT LEAST","ONE WORKER"
If I=0
Goto 8

S→R
If Z=2
1/C-S→R
// A difference this small is only rounding error.
If abs(R)≤1ᴇ⁻12M
0→R
If R=0 or Z=1 and R<0
Goto 3
1/R→X
// With whole numbers, dividing two whole numbers avoids the rounding error of 1/R.
If J
Then
  L→N
  round(abs(RL),0)→D
  N/D→X
  If R<0
  ⁻X→X
End
If Z=1
Disp "TIME TOGETHER=",X
If Z=2
Disp "WORKER ALONE=",X
If X<0
Disp "NEGATIVE MEANS A","DRAIN"
Disp "JOBS PER UNIT","OF TIME=",R
If J=0
Goto 8
// Exact form of X=N/D: only if the decimal does not end and the fraction is small.
If fPart(1ᴇ6X)=0
Goto 8
gcd(N,D)→G
If D/G≥1ᴇ4 or N/G≥1ᴇ5
Goto 8
Pause
ClrHome
Disp "EXACT ANSWER=",X►Frac
Goto 8
Lbl 3
Disp "NO SOLUTION"
If Z=1
Disp "THE JOB NEVER","GETS FINISHED"
If Z=2
Disp "THE OTHERS TAKE","THIS LONG ALONE"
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
Menu("COMBINED WORK","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
