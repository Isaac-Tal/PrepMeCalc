// PrepMeCalc: Complex Numbers (prgmCOMPLEX)
// Adds, subtracts, multiplies, divides and raises complex numbers to whole powers, and
// finds the conjugate, magnitude and angle of one number.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z,W    numbers as entered, typed like 3+4𝑖   N  power
// K      1 add, 2 subtract, 3 multiply, 4 divide, 5 power, 6 one number
// R      answer                    X  size check for powers
// I      loop counter              J  1 if the exact fractions should be shown

Lbl 1
ClrHome
1→W
0→J
Menu("COMPLEX NUMBERS","ADD",2,"SUBTRACT",3,"MULTIPLY",4,"DIVIDE",5,"POWER",6,"SIZE AND ANGLE",7)
Lbl 2
1→K
Goto A
Lbl 3
2→K
Goto A
Lbl 4
3→K
Goto A
Lbl 5
4→K
Goto A
Lbl 6
5→K
Goto A
Lbl 7
6→K
Lbl A
Disp "TYPE LIKE 3+4𝑖"
If K≥5
Input "Z=",Z
If K<5
Then
  Disp "Z"+sub("+-*/",K,1)+"W"
  Input "Z=",Z
  Input "W=",W
End
If K=5
Input "POWER=",N
If max(abs({Z,W}))>1ᴇ40 or max({abs(Z),abs(W)}≠0 and abs({Z,W})<1ᴇ⁻40)
Goto D
If K=4 and abs(W)=0
Goto B
If K=5
Goto P
ClrHome
If K=6
Goto M
If K=1
Z+W→R
If K=2
Z-W→R
If K=3
ZW→R
If K=4
Z/W→R
If K=4 and max(abs(fPart({real(Z),imag(Z),real(W),imag(W)})))=0
Then
  // The parts are whole numbers over abs(W)².
  round(abs(W)²,0)→X
  If X≤9999 and abs(Z)<1ᴇ8
  1→J
  If J and max(abs(fPart({real(R),imag(R)})))=0
  0→J
End

Lbl R
Disp "ANSWER=",R,"REAL PART=",real(R),"IMAG PART=",imag(R)
If J=0
Goto 8
Pause
ClrHome
Disp "EXACT PARTS","REAL PART=",real(R)►Frac
Disp "IMAG PART=",imag(R)►Frac
Goto 8

// Whole powers by repeated multiplication, which keeps whole numbers exact.
Lbl P
If imag(N)≠0
Goto C
If fPart(N)≠0 or abs(N)>99
Goto C
If abs(Z)=0 and N≤0
Goto E
0→X
If abs(Z)>0
abs(N*log(abs(Z)))→X
If X>95
Goto D
1→R
For(I,1,abs(N))
  RZ→R
End
If N<0
1/R→R
ClrHome
Goto R

Lbl M
Disp "CONJUGATE=",conj(Z),"MAGNITUDE=",abs(Z)
Pause
ClrHome
If abs(Z)=0
Disp "0 HAS NO ANGLE"
If abs(Z)=0
Goto 8
// angle( follows the MODE setting, so scale it by the angle of 𝑖.
angle(Z)/angle(𝑖)→X
Disp "ANGLE (DEGREES)=",90X,"ANGLE (RADIANS)=",Xπ/2
Goto 8

Lbl B
ClrHome
Disp "CANNOT DIVIDE","BY 0"
Goto 8
Lbl C
ClrHome
Disp "THE POWER MUST","BE A WHOLE","NUMBER FROM","⁻99 TO 99"
Goto 8
Lbl D
ClrHome
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"
Goto 8
Lbl E
ClrHome
Disp "0 NEEDS A POWER","GREATER THAN 0"

Lbl 8
Pause
Menu("COMPLEX NUMBERS","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
