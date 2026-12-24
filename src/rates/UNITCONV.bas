// PrepMeCalc: Unit Converter (prgmUNITCONV)
// Converts length, area, volume, mass, temperature and time.
// Every factor is exact by definition, and a year counts as 365 days.
// Copyright (c) 2026 Isaac Tal. MIT License.
//
// Z     category, 1 to 6
// A     amount entered      X  converted amount     C  degrees Celsius
// F,T   numbers of the units to convert from and to
// N     number of units     Str6  their names, 8 characters each
// ʟPM   size of each unit
// ʟPM and Str6 are temporary and deleted at the end.

Lbl 1
Menu("UNIT CONVERTER","LENGTH",A,"AREA",B,"VOLUME",C,"MASS",D,"TEMPERATURE",E,"TIME",F,"MAIN MENU",9)
Lbl A
// Factors are meters.
1→Z
"1:MM    2:CM    3:M     4:KM    5:IN    6:FT    7:YD    8:MI    "→Str6
{.001,.01,1,1000,.0254,.3048,.9144,1609.344}→ʟPM
Goto 2
Lbl B
// Factors are square meters.
2→Z
"1:CM²   2:M²    3:HA    4:KM²   5:IN²   6:FT²   7:YD²   8:ACRE  9:MI²   "→Str6
{1ᴇ⁻4,1,1ᴇ4,1ᴇ6,6.4516ᴇ⁻4,.09290304,.83612736,4046.8564224,2589988.110336}→ʟPM
Goto 2
Lbl C
// Factors are liters. FLOZ to GAL are US liquid measures. 1 ML = 1 CM³.
3→Z
"1:ML    2:L     3:M³    4:IN³   5:FT³   6:FLOZ  7:CUP   8:PT    9:QT    10:GAL  "→Str6
{.001,1,1000,.016387064,28.316846592,.0295735295625,.2365882365,.473176473,.946352946,3.785411784}→ʟPM
Goto 2
Lbl D
// Factors are grams. TON is the US ton of 2000 LB, TONNE is 1000 KG.
4→Z
"1:MG    2:G     3:KG    4:TONNE 5:OZ    6:LB    7:TON   "→Str6
{.001,1,1000,1ᴇ6,28.349523125,453.59237,907184.74}→ʟPM
Goto 2
Lbl E
5→Z
"1:°C    2:°F    3:K     "→Str6
{1,1,1}→ʟPM
Goto 2
Lbl F
// Factors are seconds.
6→Z
"1:SEC   2:MIN   3:HR    4:DAY   5:WEEK  6:YEAR  "→Str6
{1,60,3600,86400,604800,31536000}→ʟPM

Lbl 2
dim(ʟPM)→N
ClrHome
Input "AMOUNT=",A
ClrHome
If imag(A)≠0
Goto 6
If abs(A)≥1ᴇ30
Goto 7
If Z≠5 and A<0
Goto 5
// Each unit takes 8 columns, so two fit on a line.
For(I,1,N,2)
  Disp sub(Str6,8I-7,8+8(I<N))
End
Input "FROM NUMBER=",F
Input "TO NUMBER=",T
ClrHome
If max(imag({F,T})≠0)
Goto 4
If min(F,T)<1 or max(F,T)>N or max(fPart({F,T}))>0
Goto 4
If Z≠5
AʟPM(F)/ʟPM(T)→X
If Z≠5
Goto 3

// Temperature goes through Celsius.
A→X
If F=2
5(A-32)/9→X
If F=3
A-273.15→X
If X<⁻273.15
Disp "BELOW ABSOLUTE","ZERO"
If X<⁻273.15
Goto 8
X→C
If T=2
1.8C+32→X
If T=3
C+273.15→X
If F=T
A→X

Lbl 3
Disp A,sub(Str6,8F-5+(F>9),5),"EQUALS=",X,sub(Str6,8T-5+(T>9),5)
If Z=3 and max(F,T)>5
Disp "(US LIQUID)"
If Z=6 and max(F,T)=6
Disp "YEAR=365 DAYS"
Goto 8

Lbl 4
Disp "PICK A NUMBER","FROM THE LIST"
Goto 8
Lbl 5
Disp "USE 0 OR MORE"
Goto 8
Lbl 6
Disp "USE REAL NUMBERS"
Goto 8
Lbl 7
Disp "NUMBERS ARE TOO","LARGE OR TOO","SMALL"

Lbl 8
Pause
DelVar ʟPM
DelVar Str6
Menu("UNIT CONVERTER","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
