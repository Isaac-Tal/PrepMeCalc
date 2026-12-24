// PrepMeCalc: Similar Figures (prgmSIMILAR)
// Scale factor, area ratio and volume ratio from one matching pair, then missing measures.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// A,B  matching measures of figures 1 and 2      M  1 length, 2 area, 3 volume
// K    scale factor, figure 2 over figure 1      R  ratio for the missing measure
// Q    B/A, as entered     X  known measure
// ʟPM holds the length, area and volume ratios; it is deleted at the end.

Lbl 1
Menu("SIMILAR: GIVEN","TWO LENGTHS",A,"TWO AREAS",B,"TWO VOLUMES",C,"MAIN MENU",9)
Lbl A
1→M
Goto 2
Lbl B
2→M
Goto 2
Lbl C
3→M
Lbl 2
ClrHome
If M=1
Disp "MATCHING LENGTHS"
If M=2
Disp "MATCHING AREAS"
If M=3
Disp "VOLUMES"
Input "FIGURE 1=",A
Input "FIGURE 2=",B
ClrHome
{A,B}→ʟPM
If max(abs(imag(ʟPM)))>0
Goto 7
If min(ʟPM)<1ᴇ⁻10 or max(ʟPM)>1ᴇ10
Goto 7
B/A→Q
Q→K
If M=2
√(Q)→K
If M=3
³√(Q)→K
// The entered ratio is used as it is, so no digits are lost.
{K,K²,K³}→ʟPM
Q→ʟPM(M)
Disp "FIG 2 / FIG 1","SCALE FACTOR=",K,"AREA RATIO=",ʟPM(2)
Pause
ClrHome
Disp "VOLUME RATIO=",ʟPM(3)
Pause
ClrHome
Disp "AS FRACTIONS","SCALE FACTOR="
Disp K►Frac
Disp "AREA RATIO="
Disp ʟPM(2)►Frac
Disp "VOLUME RATIO="
Disp ʟPM(3)►Frac
Pause

Lbl 3
Menu("FIND A MISSING","LENGTH",D,"AREA",E,"VOLUME",F,"DONE",8)
Lbl D
1→M
Goto 4
Lbl E
2→M
Goto 4
Lbl F
3→M
Lbl 4
ClrHome
Disp "KNOWN MEASURE"
Input "VALUE=",X
ClrHome
If imag(X)≠0
Goto 7
If X<1ᴇ⁻10 or X>1ᴇ10
Goto 7
ʟPM(M)→R
Disp "IF THAT IS FIG 1","FIGURE 2=",XR,"IF THAT IS FIG 2","FIGURE 1=",X/R
Pause
Goto 3

Lbl 7
Disp "SIZES MUST BE","POSITIVE (1ᴇ⁻10","TO 1ᴇ10)"
Pause
Lbl 8
DelVar ʟPM
Menu("SIMILAR FIGURES","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
