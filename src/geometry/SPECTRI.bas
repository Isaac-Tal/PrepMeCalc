// PrepMeCalc: Special Right Triangles (prgmSPECTRI)
// Finds every side of a 45-45-90 or 30-60-90 triangle from one side, with exact radicals.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// X  side entered      S  2 for 45-45-90, 3 for 30-60-90      M  X/M is the shortest side
// A  shortest side     B  other leg     C  hypotenuse
// E  number being tested      J  1 if E is a simple fraction
// ʟPM and Str9 are temporary and deleted at the end.

Lbl 1
Menu("SPECIAL: GIVEN","45-45-90 LEG",A,"45-45-90 HYP",B,"30-60-90 SHORT",C,"30-60-90 LONG",D,"30-60-90 HYP",E,"MAIN MENU",9)
Lbl A
2→S
1→M
Goto 2
Lbl B
2→S
√(2)→M
Goto 3
Lbl C
3→S
1→M
Goto 2
Lbl D
3→S
√(3)→M
Goto 2
Lbl E
3→S
2→M
Goto 3
Lbl 2
ClrHome
Input "LEG=",X
Goto 4
Lbl 3
ClrHome
Input "HYPOTENUSE=",X

Lbl 4
ClrHome
If imag(X)≠0
Goto 7
If X<1ᴇ⁻20 or X>1ᴇ20
Goto 7
X/M→A
If S=2
Then
  A→B
  A√(2)→C
  Disp "EACH LEG=",A
Else
  A√(3)→B
  2A→C
  Disp "SHORT LEG=",A,"LONG LEG=",B
End
Disp "HYPOTENUSE=",C
Pause

// Exact sides: every side is a simple fraction, or one times √(S). Skipped if X is neither.
For(I,1,2)
  X→E
  If I=2
  X/√(S)→E
  E<1ᴇ5 and abs(round(3600E,0)-3600E)≤4ᴇ⁻9E→J
  If J
  2→I
End
If J=0
Goto 5
{A,B,C}→ʟPM
"SHORT= LONG=  HYP="→Str9
If S=2
"  LEG=  LEG=  HYP="→Str9
ClrHome
Disp "EXACT VALUES"
// The two legs of a 45-45-90 are equal, so that one starts at 2.
For(I,4-S,3)
  ʟPM(I)→E
  If abs(round(3600E,0)-3600E)≤4ᴇ⁻9E
  Then
    Disp sub(Str9,6I-5,6)
  Else
    E/√(S)→E
    If S=2
    Disp sub(Str9,6I-5,6)+"√(2) TIMES"
    If S=3
    Disp sub(Str9,6I-5,6)+"√(3) TIMES"
  End
  Disp E►Frac
End
Pause

Lbl 5
ClrHome
Disp "AREA=",AB/2,"PERIMETER=",A+B+C
Goto 8

Lbl 7
Disp "SIZES MUST BE","POSITIVE (1ᴇ⁻20","TO 1ᴇ20)"

Lbl 8
Pause
DelVar ʟPM
DelVar Str9
Menu("SPECIAL RIGHT","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
