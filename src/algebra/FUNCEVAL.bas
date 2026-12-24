// PrepMeCalc: Function Evaluator (prgmFUNCEVAL)
// Evaluates F(X), F(G(X)), G(F(X)), combinations of F and G, and a table of values.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Str0, Str9  F and G as typed, deleted at the end
// K           tool: 1 F(X), 2 F(G(X)), 3 G(F(X)), 4 F and G, 5 table
// X           input value           A,B  F and G values or inner and final results
// C           table start           S    table step
//
// TI-BASIC cannot catch an error inside a typed formula. A misspelled formula, or an X
// outside its domain (such as 1/X at 0), shows the calculator's own error screen.

Lbl 1
ClrHome
0→S
Menu("FUNCTIONS","F(X)",2,"F(G(X))",3,"G(F(X))",4,"F AND G AT X",5,"TABLE OF F",6)
Lbl 2
1→K
Goto 7
Lbl 3
2→K
Goto 7
Lbl 4
3→K
Goto 7
Lbl 5
4→K
Goto 7
Lbl 6
5→K
Lbl 7
Disp "USE X, AS IN","2X²+1"
Input "F(X)=",Str0
If length(Str0)=0
Goto A
If K=1 or K=5
Goto B
Input "G(X)=",Str9
If length(Str9)=0
Goto A
Lbl B
If K≠5
Input "X=",X
If K=5
Then
  Input "FIRST X=",X
  Input "STEP=",S
End
If imag(S)≠0
Goto C
If K=5 and (imag(X)≠0 or S=0)
Goto C
ClrHome
If K=1
Disp "F(X)=",expr(Str0)
If K=2
Then
  expr(Str9)→A
  A→X
  expr(Str0)→B
  Disp "G(X)=",A,"F(G(X))=",B
End
If K=3
Then
  expr(Str0)→A
  A→X
  expr(Str9)→B
  Disp "F(X)=",A,"G(F(X))=",B
End
If K=4
Then
  expr(Str0)→A
  expr(Str9)→B
  Disp "F(X)=",A,"G(X)=",B
  Pause
  ClrHome
  Disp "F+G=",A+B,"F-G=",A-B
  Pause
  ClrHome
  Disp "F*G=",AB,"F/G="
  If abs(B)>0
  Disp A/B
  If abs(B)=0
  Disp "UNDEFINED, G=0"
End
If K=5
Then
  X→C
  Disp "{X F(X)}"
  For(I,0,5)
    C+IS→X
    Disp {X,expr(Str0)}
  End
End
Goto 8

Lbl A
ClrHome
Disp "ENTER A FORMULA","THAT USES X"
Goto 8
Lbl C
ClrHome
Disp "USE REAL NUMBERS","AND A STEP THAT","IS NOT 0"

Lbl 8
Pause
DelVar Str0
DelVar Str9
Menu("FUNCTIONS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
