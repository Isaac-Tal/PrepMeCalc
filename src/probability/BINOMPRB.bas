// PrepMeCalc: Binomial Probability (prgmBINOMPRB)
// Chance of K successes in N independent trials: exact, cumulative or a range.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// N,P    trials and chance of success in each
// J,K    first and last number of successes that count
// M      tool picked, 1 to 6        X  answer
// T,U,V,W  fraction search: V is the denominator
// ʟPM, Str6 are temporary and deleted at the end.

Lbl 1
Menu("BINOMIAL PROB","EXACTLY K",2,"AT MOST K",3,"AT LEAST K",4,"FEWER THAN K",5,"MORE THAN K",6,"FROM J TO K",7,"QUIT",0)
Lbl 2
1→M
"P(X=K)="→Str6
Goto A
Lbl 3
2→M
"P(X≤K)="→Str6
Goto A
Lbl 4
3→M
"P(X≥K)="→Str6
Goto A
Lbl 5
4→M
"P(X<K)="→Str6
Goto A
Lbl 6
5→M
"P(X>K)="→Str6
Goto A
Lbl 7
6→M
"P(J≤X≤K)="→Str6

Lbl A
ClrHome
Disp "BINOMIAL PROB"
Input "TRIALS N=",N
Input "SUCCESS P=",P
0→J
If M=6
Input "J=",J
Input "K=",K
ClrHome
{N,P,J,K}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto E
If P<0 or P-1>0
Goto P
// The list of N+1 probabilities can hold 999 numbers.
If fPart(N)≠0 or N<1 or N>998
Goto N
If fPart(J)≠0 or fPart(K)≠0 or min(J,K)<0
Goto K

// Turn the question into J≤X≤K. J>K means it cannot happen.
If M=6
Then
  max(J,K)→T
  min(J,K)→J
  T→K
End
If M=1
K→J
If M=4
K-1→K
If M=5
K+1→J
If M=3
K→J
If M=3 or M=5
N→K
min(K,N)→K
0→X
If J≤K
Then
  If fPart(P)=0
  Then
    // P is 0 or 1, so X is always NP.
    J≤NP and NP≤K→X
  Else
    min(1,sum(binompdf(N,P),J+1,K+1))→X
  End
End
Disp Str6,X
Pause

// Continued fractions find the denominator V of X. Skip the page if there is no small one.
0→U
1→V
X→W
While V<ᴇ4 and abs(XV-round(XV,0))>3ᴇ⁻13XV
  fPart(W)⁻¹→W
  Vint(W)+U→T
  V→U
  T→V
End
If V>1 and V<ᴇ4
Then
  ClrHome
  Disp "EXACT ANSWER",Str6,round(XV,0)/V►Frac
  Pause
End
ClrHome
Disp "MEAN=",NP,"STD DEV=",√(NP(1-P))
Goto 8

Lbl E
Disp "USE REAL NUMBERS"
Goto 8
Lbl P
Disp "P MUST BE FROM","0 TO 1"
Goto 8
Lbl N
Disp "N MUST BE A","WHOLE NUMBER,","1 TO 998"
Goto 8
Lbl K
Disp "SUCCESSES MUST","BE WHOLE, 0 OR","MORE"

Lbl 8
Pause
DelVar ʟPM
DelVar Str6
Menu("BINOMIAL PROB","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
