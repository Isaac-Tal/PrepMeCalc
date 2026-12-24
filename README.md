# PrepMeCalc

**Free, open-source TI-84 programs for math class and for SAT and ACT practice.**

[![Build and test](https://github.com/Isaac-Tal/PrepMeCalc/actions/workflows/build.yml/badge.svg)](https://github.com/Isaac-Tal/PrepMeCalc/actions/workflows/build.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Calculator: TI-84 Plus CE](https://img.shields.io/badge/calculator-TI--84%20Plus%20CE-black.svg)
![Language: TI-BASIC](https://img.shields.io/badge/language-TI--BASIC-green.svg)

PrepMeCalc is a collection of 90 small calculator programs, plus 10 menus that tie them together. Each one is a real `.8xp` file you copy to your calculator, with readable source code beside it. It is made by Isaac Tal and belongs with PrepMeSAT and PrepMeACT.

> [!IMPORTANT]
> These are study tools. **Remove them before an official test.** The SAT requires you to remove programs with algebra functionality, and the ACT requires you to remove programs with computer algebra functionality. See [exam rules](docs/EXAM-POLICY.md).

## Features

- Runs as ordinary TI-BASIC: no jailbreak, shell, or Python needed.
- Shows exact answers, such as `(-3+2√(6))/3`, beside decimals where practical.
- Handles the awkward cases: no solution, infinitely many solutions, complex roots, impossible input.
- Leaves your lists L₁ to L₆, Y= equations, and MODE settings alone.
- Every program works by itself. The menus are optional.

## Get a program

1. Find it in the [program directory](#program-directory) and click its **Download** link.
2. Connect your calculator and send the file with TI Connect CE.
3. Press `PRGM`, pick the program, and press `ENTER` twice.

For step-by-step help on Windows and macOS, see the [installation guide](docs/INSTALL.md). To use the menus, install a category's programs with its launcher. To get everything, install all the files with `PREPME`.

## Example

`QUAD` solving 3X²+6X-5=0:

```
QUADRATIC SOLVER            2 REAL ROOTS                EXACT ROOTS
AX²+BX+C=0                  X1=                         X1=
A=3                                 -2.632993162        (-3-2√(6))/3
B=6                         X2=                         X2=
C=-5                                 .6329931619        (-3+2√(6))/3
                            DISCRIMINANT=
                                              96
```

## Supported calculators

| Calculator | Support |
|---|---|
| TI-84 Plus CE, TI-84 Plus CE Python Edition | Main target |
| TI-84 Plus, TI-84 Plus Silver Edition (OS 2.55MP) | Programs marked "84 Plus" in the directory. Long exact answers and complex numbers can be cut off on the narrower screen. |

The TI-84 Evo uses a different file format and is not supported.

## Memory

Programs must be in RAM to run from a menu. A TI-84 Plus CE has about 154,000 bytes of RAM and a TI-84 Plus about 24,000, so on the older models install only the programs you need.

<!-- memory:start -->
| Set | Programs ready | Calculator memory |
|---|---:|---:|
| Algebra and its launcher | 15 of 15 | 19,167 bytes |
| Coordinate Geometry and its launcher | 10 of 10 | 12,668 bytes |
| Geometry and its launcher | 13 of 13 | 15,204 bytes |
| Trigonometry and its launcher | 7 of 7 | 6,763 bytes |
| Statistics and its launcher | 9 of 9 | 10,286 bytes |
| Probability and its launcher | 5 of 5 | 6,660 bytes |
| Percentages, Rates & Financial Math and its launcher | 12 of 12 | 14,266 bytes |
| Sequences & Number Theory and its launcher | 9 of 9 | 11,046 bytes |
| Advanced Mathematics and its launcher | 10 of 10 | 12,489 bytes |
| **Everything, with PREPME** | **90 of 90** | **108,946 bytes** |
<!-- memory:end -->

## Program directory

This table is generated from the build, so a program gets a download link only after it passes its tests.

<!-- directory:start -->
### Algebra

Equations, inequalities, fractions, radicals, exponents and polynomials.

| Program | Description | Calculator Filename | Compatibility | Download | Source Code | Status |
|---|---|---|---|---|---|---|
| Quadratic Solver | Real and complex roots, vertex, discriminant and axis of symmetry | `QUAD` | CE, 84 Plus | [QUAD.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/QUAD.8xp) | [Source](src/algebra/QUAD.bas) | Mathematically Verified |
| Polynomial Solver | Numerical roots of higher-degree polynomials | `POLYROOT` | CE, 84 Plus | [POLYROOT.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/POLYROOT.8xp) | [Source](src/algebra/POLYROOT.bas) | Mathematically Verified |
| System of Equations | 2×2 and 3×3 linear systems | `LINSYS` | CE, 84 Plus | [LINSYS.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/LINSYS.8xp) | [Source](src/algebra/LINSYS.bas) | Mathematically Verified |
| Linear Equation Solver | Solve for unknown variables in linear equations | `LINSOLVE` | CE, 84 Plus | [LINSOLVE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/LINSOLVE.8xp) | [Source](src/algebra/LINSOLVE.bas) | Mathematically Verified |
| Inequality Solver | Linear and quadratic inequalities | `INEQUAL` | CE, 84 Plus | [INEQUAL.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/INEQUAL.8xp) | [Source](src/algebra/INEQUAL.bas) | Mathematically Verified |
| Absolute Value Solver | Absolute value equations and inequalities | `ABSVAL` | CE, 84 Plus | [ABSVAL.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/ABSVAL.8xp) | [Source](src/algebra/ABSVAL.bas) | Mathematically Verified |
| Radical Simplifier | Simplify square roots into reduced radical form | `RADICAL` | CE, 84 Plus | [RADICAL.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/RADICAL.8xp) | [Source](src/algebra/RADICAL.bas) | Mathematically Verified |
| Fraction Toolkit | Simplification, conversion and arithmetic with fractions | `FRACTION` | CE, 84 Plus | [FRACTION.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/FRACTION.8xp) | [Source](src/algebra/FRACTION.bas) | Mathematically Verified |
| Exponent Solver | Solve numerical exponential equations | `EXPSOLVE` | CE, 84 Plus | [EXPSOLVE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/EXPSOLVE.8xp) | [Source](src/algebra/EXPSOLVE.bas) | Mathematically Verified |
| Logarithm Toolkit | Change of base and logarithmic calculations | `LOGTOOL` | CE, 84 Plus | [LOGTOOL.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/LOGTOOL.8xp) | [Source](src/algebra/LOGTOOL.bas) | Mathematically Verified |
| Proportion Solver | Solve missing values in proportions | `PROPOR` | CE, 84 Plus | [PROPOR.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/PROPOR.8xp) | [Source](src/algebra/PROPOR.bas) | Mathematically Verified |
| Function Evaluator | Function evaluation and composition | `FUNCEVAL` | CE, 84 Plus | [FUNCEVAL.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/FUNCEVAL.8xp) | [Source](src/algebra/FUNCEVAL.bas) | Mathematically Verified |
| Polynomial Division | Synthetic division and remainder | `POLYDIV` | CE, 84 Plus | [POLYDIV.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/POLYDIV.8xp) | [Source](src/algebra/POLYDIV.bas) | Mathematically Verified |
| Factoring Toolkit | Integer factors and quadratic factorization | `FACTOR` | CE, 84 Plus | [FACTOR.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/FACTOR.8xp) | [Source](src/algebra/FACTOR.bas) | Mathematically Verified |
| Complex Numbers | Arithmetic, magnitude and conjugates | `COMPLEX` | CE, 84 Plus | [COMPLEX.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/algebra/COMPLEX.8xp) | [Source](src/algebra/COMPLEX.bas) | Mathematically Verified |

### Coordinate Geometry

Points, lines, circles, parabolas and transformations on the plane.

| Program | Description | Calculator Filename | Compatibility | Download | Source Code | Status |
|---|---|---|---|---|---|---|
| Slope Calculator | Slope between two points | `SLOPE` | CE, 84 Plus | [SLOPE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/coordinate-geometry/SLOPE.8xp) | [Source](src/coordinate-geometry/SLOPE.bas) | Mathematically Verified |
| Distance Calculator | Distance between coordinates | `DISTANCE` | CE, 84 Plus | [DISTANCE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/coordinate-geometry/DISTANCE.8xp) | [Source](src/coordinate-geometry/DISTANCE.bas) | Mathematically Verified |
| Midpoint Calculator | Midpoint and missing endpoints | `MIDPOINT` | CE, 84 Plus | [MIDPOINT.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/coordinate-geometry/MIDPOINT.8xp) | [Source](src/coordinate-geometry/MIDPOINT.bas) | Mathematically Verified |
| Line Equation Solver | Point-slope, standard and slope-intercept forms | `LINEEQ` | CE, 84 Plus | [LINEEQ.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/coordinate-geometry/LINEEQ.8xp) | [Source](src/coordinate-geometry/LINEEQ.bas) | Mathematically Verified |
| Parallel & Perpendicular Lines | Slopes and equations of parallel and perpendicular lines | `PARAPERP` | CE, 84 Plus | [PARAPERP.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/coordinate-geometry/PARAPERP.8xp) | [Source](src/coordinate-geometry/PARAPERP.bas) | Mathematically Verified |
| Intersection Finder | Intersection of two lines | `INTERSCT` | CE, 84 Plus | [INTERSCT.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/coordinate-geometry/INTERSCT.8xp) | [Source](src/coordinate-geometry/INTERSCT.bas) | Mathematically Verified |
| Circle Equation Solver | Center, radius and standard form of a circle | `CIRCLEEQ` | CE, 84 Plus | [CIRCLEEQ.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/coordinate-geometry/CIRCLEEQ.8xp) | [Source](src/coordinate-geometry/CIRCLEEQ.bas) | Mathematically Verified |
| Parabola Toolkit | Vertex, intercepts, focus and directrix | `PARABOLA` | CE, 84 Plus | [PARABOLA.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/coordinate-geometry/PARABOLA.8xp) | [Source](src/coordinate-geometry/PARABOLA.bas) | Mathematically Verified |
| Transformation Toolkit | Reflections, rotations, translations and dilations | `TRANSFRM` | CE, 84 Plus | [TRANSFRM.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/coordinate-geometry/TRANSFRM.8xp) | [Source](src/coordinate-geometry/TRANSFRM.bas) | Mathematically Verified |
| Coordinate Area | Polygon area using the shoelace formula | `COORAREA` | CE, 84 Plus | [COORAREA.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/coordinate-geometry/COORAREA.8xp) | [Source](src/coordinate-geometry/COORAREA.bas) | Mathematically Verified |

### Geometry

Plane figures, solids, circles, triangles, polygons and angles.

| Program | Description | Calculator Filename | Compatibility | Download | Source Code | Status |
|---|---|---|---|---|---|---|
| 2D Geometry Toolkit | Area, perimeter and missing dimensions of 12 plane shapes | `GEOM2D` | CE, 84 Plus | [GEOM2D.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/GEOM2D.8xp) | [Source](src/geometry/GEOM2D.bas) | Mathematically Verified |
| 3D Geometry Toolkit | Volume, lateral and total surface area of 12 solids | `GEOM3D` | CE, 84 Plus | [GEOM3D.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/GEOM3D.8xp) | [Source](src/geometry/GEOM3D.bas) | Mathematically Verified |
| Circle Toolkit | Radius, diameter, circumference and area | `CIRCLE` | CE, 84 Plus | [CIRCLE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/CIRCLE.8xp) | [Source](src/geometry/CIRCLE.bas) | Mathematically Verified |
| Arc & Sector Solver | Arc length, sector area and central angles | `ARCSECT` | CE, 84 Plus | [ARCSECT.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/ARCSECT.8xp) | [Source](src/geometry/ARCSECT.bas) | Mathematically Verified |
| Triangle Solver | Missing sides, angles, area and perimeter | `TRIANGLE` | CE, 84 Plus | [TRIANGLE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/TRIANGLE.8xp) | [Source](src/geometry/TRIANGLE.bas) | Mathematically Verified |
| Right Triangle Solver | Pythagorean theorem and trigonometry | `RTTRI` | CE, 84 Plus | [RTTRI.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/RTTRI.8xp) | [Source](src/geometry/RTTRI.bas) | Mathematically Verified |
| Special Right Triangles | 30-60-90 and 45-45-90 triangles | `SPECTRI` | CE, 84 Plus | [SPECTRI.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/SPECTRI.8xp) | [Source](src/geometry/SPECTRI.bas) | Mathematically Verified |
| Similar Figures | Scale factors, area and volume ratios | `SIMILAR` | CE, 84 Plus | [SIMILAR.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/SIMILAR.8xp) | [Source](src/geometry/SIMILAR.bas) | Mathematically Verified |
| Polygon Solver | Interior angles, exterior angles and diagonals | `POLYGON` | CE, 84 Plus | [POLYGON.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/POLYGON.8xp) | [Source](src/geometry/POLYGON.bas) | Mathematically Verified |
| Regular Polygon Solver | Apothem, side length, area and perimeter | `REGPOLY` | CE, 84 Plus | [REGPOLY.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/REGPOLY.8xp) | [Source](src/geometry/REGPOLY.bas) | Mathematically Verified |
| Angle Solver | Complementary, supplementary and triangle angles | `ANGLES` | CE, 84 Plus | [ANGLES.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/ANGLES.8xp) | [Source](src/geometry/ANGLES.bas) | Mathematically Verified |
| Heron's Formula | Triangle area from three sides | `HERON` | CE, 84 Plus | [HERON.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/HERON.8xp) | [Source](src/geometry/HERON.bas) | Mathematically Verified |
| Inscribed Angle Solver | Central angles, inscribed angles and intercepted arcs | `INSCRIBE` | CE, 84 Plus | [INSCRIBE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/geometry/INSCRIBE.8xp) | [Source](src/geometry/INSCRIBE.bas) | Mathematically Verified |

### Trigonometry

Trigonometric functions, triangle laws, radians and graphs.

| Program | Description | Calculator Filename | Compatibility | Download | Source Code | Status |
|---|---|---|---|---|---|---|
| Trigonometry Toolkit | All six trigonometric functions | `TRIGFUNC` | CE, 84 Plus | [TRIGFUNC.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/trigonometry/TRIGFUNC.8xp) | [Source](src/trigonometry/TRIGFUNC.bas) | Mathematically Verified |
| Inverse Trigonometry | Find missing angles | `INVTRIG` | CE, 84 Plus | [INVTRIG.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/trigonometry/INVTRIG.8xp) | [Source](src/trigonometry/INVTRIG.bas) | Mathematically Verified |
| Law of Sines | Law of sines, including ambiguous SSA cases | `LAWSINES` | CE, 84 Plus | [LAWSINES.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/trigonometry/LAWSINES.8xp) | [Source](src/trigonometry/LAWSINES.bas) | Mathematically Verified |
| Law of Cosines | SAS and SSS triangles | `LAWCOS` | CE, 84 Plus | [LAWCOS.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/trigonometry/LAWCOS.8xp) | [Source](src/trigonometry/LAWCOS.bas) | Mathematically Verified |
| Degree & Radian Converter | Degrees, radians and multiples of π | `DEGRAD` | CE, 84 Plus | [DEGRAD.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/trigonometry/DEGRAD.8xp) | [Source](src/trigonometry/DEGRAD.bas) | Mathematically Verified |
| Unit Circle Calculator | Coordinates and trigonometric values on the unit circle | `UNITCIRC` | CE, 84 Plus | [UNITCIRC.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/trigonometry/UNITCIRC.8xp) | [Source](src/trigonometry/UNITCIRC.bas) | Mathematically Verified |
| Trig Graph Analyzer | Amplitude, period, phase shift and vertical shift | `TRIGWAVE` | CE, 84 Plus | [TRIGWAVE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/trigonometry/TRIGWAVE.8xp) | [Source](src/trigonometry/TRIGWAVE.bas) | Mathematically Verified |

### Statistics

Describing data, regression, z-scores and margin of error.

| Program | Description | Calculator Filename | Compatibility | Download | Source Code | Status |
|---|---|---|---|---|---|---|
| Descriptive Statistics | Mean, median, mode and range | `DESCSTAT` | CE, 84 Plus | [DESCSTAT.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/statistics/DESCSTAT.8xp) | [Source](src/statistics/DESCSTAT.bas) | Mathematically Verified |
| Standard Deviation | Population and sample standard deviation and variance | `STDDEV` | CE, 84 Plus | [STDDEV.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/statistics/STDDEV.8xp) | [Source](src/statistics/STDDEV.bas) | Mathematically Verified |
| Quartile Calculator | Quartiles, IQR and outlier detection | `QUARTILE` | CE, 84 Plus | [QUARTILE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/statistics/QUARTILE.8xp) | [Source](src/statistics/QUARTILE.bas) | Mathematically Verified |
| Weighted Average | Weighted means and missing values | `WTDAVG` | CE, 84 Plus | [WTDAVG.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/statistics/WTDAVG.8xp) | [Source](src/statistics/WTDAVG.bas) | Mathematically Verified |
| Linear Regression | Line of best fit, correlation and predictions | `LINREG` | CE, 84 Plus | [LINREG.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/statistics/LINREG.8xp) | [Source](src/statistics/LINREG.bas) | Mathematically Verified |
| Exponential Regression | Exponential models and predictions | `EXPREG` | CE, 84 Plus | [EXPREG.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/statistics/EXPREG.8xp) | [Source](src/statistics/EXPREG.bas) | Mathematically Verified |
| Z-Score Calculator | Standardized scores and normal probabilities | `ZSCORE` | CE, 84 Plus | [ZSCORE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/statistics/ZSCORE.8xp) | [Source](src/statistics/ZSCORE.bas) | Mathematically Verified |
| Combined Mean | Combine datasets using means and sample sizes | `COMBMEAN` | CE, 84 Plus | [COMBMEAN.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/statistics/COMBMEAN.8xp) | [Source](src/statistics/COMBMEAN.bas) | Mathematically Verified |
| Margin of Error | Confidence intervals for proportions under appropriate assumptions | `MARGERR` | CE, 84 Plus | [MARGERR.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/statistics/MARGERR.8xp) | [Source](src/statistics/MARGERR.bas) | Mathematically Verified |

### Probability

Events, counting, distributions and two-way tables.

| Program | Description | Calculator Filename | Compatibility | Download | Source Code | Status |
|---|---|---|---|---|---|---|
| Probability Toolkit | Independent, dependent and conditional probability | `PROBTOOL` | CE, 84 Plus | [PROBTOOL.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/probability/PROBTOOL.8xp) | [Source](src/probability/PROBTOOL.bas) | Mathematically Verified |
| Permutations & Combinations | nPr, nCr and factorials | `PERMCOMB` | CE, 84 Plus | [PERMCOMB.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/probability/PERMCOMB.8xp) | [Source](src/probability/PERMCOMB.bas) | Mathematically Verified |
| Binomial Probability | Exact and cumulative binomial probabilities | `BINOMPRB` | CE, 84 Plus | [BINOMPRB.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/probability/BINOMPRB.8xp) | [Source](src/probability/BINOMPRB.bas) | Mathematically Verified |
| Expected Value | Expected outcomes from probability distributions | `EXPVALUE` | CE, 84 Plus | [EXPVALUE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/probability/EXPVALUE.8xp) | [Source](src/probability/EXPVALUE.bas) | Mathematically Verified |
| Two-Way Table Solver | Marginal, joint and conditional frequencies | `TWOWAY` | CE, 84 Plus | [TWOWAY.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/probability/TWOWAY.8xp) | [Source](src/probability/TWOWAY.bas) | Mathematically Verified |

### Percentages, Rates & Financial Math

Percentages, interest, growth, motion, work, mixtures and units.

| Program | Description | Calculator Filename | Compatibility | Download | Source Code | Status |
|---|---|---|---|---|---|---|
| Percentage Toolkit | Percentages and reverse percentages | `PERCENT` | CE, 84 Plus | [PERCENT.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/PERCENT.8xp) | [Source](src/rates/PERCENT.bas) | Mathematically Verified |
| Percentage Change | Increase, decrease and successive changes | `PCTCHNG` | CE, 84 Plus | [PCTCHNG.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/PCTCHNG.8xp) | [Source](src/rates/PCTCHNG.bas) | Mathematically Verified |
| Exponential Growth & Decay | Initial value, final value, rate and time | `GROWTH` | CE, 84 Plus | [GROWTH.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/GROWTH.8xp) | [Source](src/rates/GROWTH.bas) | Mathematically Verified |
| Simple Interest | Principal, interest, rate and time | `SIMPLINT` | CE, 84 Plus | [SIMPLINT.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/SIMPLINT.8xp) | [Source](src/rates/SIMPLINT.bas) | Mathematically Verified |
| Compound Interest | Periodic and continuous compounding | `COMPINT` | CE, 84 Plus | [COMPINT.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/COMPINT.8xp) | [Source](src/rates/COMPINT.bas) | Mathematically Verified |
| Doubling & Half-Life | Growth and decay time calculations | `HALFLIFE` | CE, 84 Plus | [HALFLIFE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/HALFLIFE.8xp) | [Source](src/rates/HALFLIFE.bas) | Mathematically Verified |
| Distance, Rate & Time | Solve for any missing variable | `DISTRATE` | CE, 84 Plus | [DISTRATE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/DISTRATE.8xp) | [Source](src/rates/DISTRATE.bas) | Mathematically Verified |
| Combined Work | Multiple workers completing a task | `WORKRATE` | CE, 84 Plus | [WORKRATE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/WORKRATE.8xp) | [Source](src/rates/WORKRATE.bas) | Mathematically Verified |
| Mixture Solver | Concentrations and weighted mixtures | `MIXTURE` | CE, 84 Plus | [MIXTURE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/MIXTURE.8xp) | [Source](src/rates/MIXTURE.bas) | Mathematically Verified |
| Unit Converter | Length, area, volume, mass, temperature and time | `UNITCONV` | CE, 84 Plus | [UNITCONV.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/UNITCONV.8xp) | [Source](src/rates/UNITCONV.bas) | Mathematically Verified |
| Ratio Solver | Equivalent ratios and splitting totals | `RATIO` | CE, 84 Plus | [RATIO.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/RATIO.8xp) | [Source](src/rates/RATIO.bas) | Mathematically Verified |
| Density Solver | Mass, volume and density | `DENSITY` | CE, 84 Plus | [DENSITY.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/rates/DENSITY.8xp) | [Source](src/rates/DENSITY.bas) | Mathematically Verified |

### Sequences & Number Theory

Sequences, series, primes, divisors and scientific notation.

| Program | Description | Calculator Filename | Compatibility | Download | Source Code | Status |
|---|---|---|---|---|---|---|
| Arithmetic Sequences | Common difference, nth term and missing terms | `ARITHSEQ` | CE, 84 Plus | [ARITHSEQ.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/sequences/ARITHSEQ.8xp) | [Source](src/sequences/ARITHSEQ.bas) | Mathematically Verified |
| Geometric Sequences | Common ratio, nth term and missing terms | `GEOSEQ` | CE, 84 Plus | [GEOSEQ.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/sequences/GEOSEQ.8xp) | [Source](src/sequences/GEOSEQ.bas) | Mathematically Verified |
| Arithmetic Series | Finite arithmetic sums | `ARITHSER` | CE, 84 Plus | [ARITHSER.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/sequences/ARITHSER.8xp) | [Source](src/sequences/ARITHSER.bas) | Mathematically Verified |
| Geometric Series | Finite and convergent infinite sums | `GEOSER` | CE, 84 Plus | [GEOSER.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/sequences/GEOSER.8xp) | [Source](src/sequences/GEOSER.bas) | Mathematically Verified |
| Prime Factorization | Prime factors and multiplicities | `PRIMEFAC` | CE, 84 Plus | [PRIMEFAC.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/sequences/PRIMEFAC.8xp) | [Source](src/sequences/PRIMEFAC.bas) | Mathematically Verified |
| GCF & LCM | Greatest common factor and least common multiple | `GCFLCM` | CE, 84 Plus | [GCFLCM.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/sequences/GCFLCM.8xp) | [Source](src/sequences/GCFLCM.bas) | Mathematically Verified |
| Divisors Calculator | List, count and sum positive divisors | `DIVISORS` | CE, 84 Plus | [DIVISORS.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/sequences/DIVISORS.8xp) | [Source](src/sequences/DIVISORS.bas) | Mathematically Verified |
| Remainder Calculator | Quotients and remainders | `REMAINDR` | CE, 84 Plus | [REMAINDR.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/sequences/REMAINDR.8xp) | [Source](src/sequences/REMAINDR.bas) | Mathematically Verified |
| Scientific Notation | Conversion and arithmetic in scientific notation | `SCINOT` | CE, 84 Plus | [SCINOT.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/sequences/SCINOT.8xp) | [Source](src/sequences/SCINOT.bas) | Mathematically Verified |

### Advanced Mathematics

Matrices, vectors, polar coordinates, calculus and conics.

| Program | Description | Calculator Filename | Compatibility | Download | Source Code | Status |
|---|---|---|---|---|---|---|
| Matrix Toolkit | Multiplication, determinants, inverses and RREF | `MATRIX` | CE, 84 Plus | [MATRIX.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/advanced/MATRIX.8xp) | [Source](src/advanced/MATRIX.bas) | Mathematically Verified |
| Vector Toolkit | Magnitude, direction, dot product and angle | `VECTOR` | CE, 84 Plus | [VECTOR.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/advanced/VECTOR.8xp) | [Source](src/advanced/VECTOR.bas) | Mathematically Verified |
| Polar Coordinates | Rectangular and polar conversion | `POLAR` | CE, 84 Plus | [POLAR.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/advanced/POLAR.8xp) | [Source](src/advanced/POLAR.bas) | Mathematically Verified |
| Binomial Theorem | Expansion coefficients and individual terms | `BINOMTHM` | CE, 84 Plus | [BINOMTHM.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/advanced/BINOMTHM.8xp) | [Source](src/advanced/BINOMTHM.bas) | Mathematically Verified |
| Numerical Derivatives | Derivative approximations at a point | `DERIV` | CE, 84 Plus | [DERIV.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/advanced/DERIV.8xp) | [Source](src/advanced/DERIV.bas) | Mathematically Verified |
| Numerical Integration | Definite integral approximations | `INTEGRAL` | CE, 84 Plus | [INTEGRAL.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/advanced/INTEGRAL.8xp) | [Source](src/advanced/INTEGRAL.bas) | Mathematically Verified |
| Limits | Numerical left- and right-hand estimates | `LIMITS` | CE, 84 Plus | [LIMITS.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/advanced/LIMITS.8xp) | [Source](src/advanced/LIMITS.bas) | Mathematically Verified |
| Riemann Sums | Left, right, midpoint and trapezoidal approximations | `RIEMANN` | CE, 84 Plus | [RIEMANN.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/advanced/RIEMANN.8xp) | [Source](src/advanced/RIEMANN.bas) | Mathematically Verified |
| Conic Sections | Ellipse, hyperbola, parabola and circle properties | `CONICS` | CE, 84 Plus | [CONICS.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/advanced/CONICS.8xp) | [Source](src/advanced/CONICS.bas) | Mathematically Verified |
| Newton's Method | Numerical root approximations | `NEWTON` | CE, 84 Plus | [NEWTON.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/advanced/NEWTON.8xp) | [Source](src/advanced/NEWTON.bas) | Mathematically Verified |

### Launchers

Menus that run the other programs.

| Program | Description | Calculator Filename | Compatibility | Download | Source Code | Status |
|---|---|---|---|---|---|---|
| Algebra Launcher | Menu for Algebra | `ALGEBRA` | CE, 84 Plus | [ALGEBRA.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/launchers/ALGEBRA.8xp) | [Source](src/launchers/ALGEBRA.bas) | Mathematically Verified |
| Coordinate Geometry Launcher | Menu for Coordinate Geometry | `COORD` | CE, 84 Plus | [COORD.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/launchers/COORD.8xp) | [Source](src/launchers/COORD.bas) | Mathematically Verified |
| Geometry Launcher | Menu for Geometry | `GEOMETRY` | CE, 84 Plus | [GEOMETRY.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/launchers/GEOMETRY.8xp) | [Source](src/launchers/GEOMETRY.bas) | Mathematically Verified |
| Trigonometry Launcher | Menu for Trigonometry | `TRIG` | CE, 84 Plus | [TRIG.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/launchers/TRIG.8xp) | [Source](src/launchers/TRIG.bas) | Mathematically Verified |
| Statistics Launcher | Menu for Statistics | `STATS` | CE, 84 Plus | [STATS.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/launchers/STATS.8xp) | [Source](src/launchers/STATS.bas) | Mathematically Verified |
| Probability Launcher | Menu for Probability | `PROB` | CE, 84 Plus | [PROB.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/launchers/PROB.8xp) | [Source](src/launchers/PROB.bas) | Mathematically Verified |
| Percentages, Rates & Financial Math Launcher | Menu for Percentages, Rates & Financial Math | `RATES` | CE, 84 Plus | [RATES.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/launchers/RATES.8xp) | [Source](src/launchers/RATES.bas) | Mathematically Verified |
| Sequences & Number Theory Launcher | Menu for Sequences & Number Theory | `SEQUENCE` | CE, 84 Plus | [SEQUENCE.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/launchers/SEQUENCE.8xp) | [Source](src/launchers/SEQUENCE.bas) | Mathematically Verified |
| Advanced Mathematics Launcher | Menu for Advanced Mathematics | `ADVANCED` | CE, 84 Plus | [ADVANCED.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/launchers/ADVANCED.8xp) | [Source](src/launchers/ADVANCED.bas) | Mathematically Verified |
| PrepMeCalc Master Launcher | Menu for every installed category | `PREPME` | CE, 84 Plus | [PREPME.8xp](https://github.com/Isaac-Tal/PrepMeCalc/raw/main/programs/launchers/PREPME.8xp) | [Source](src/launchers/PREPME.bas) | Mathematically Verified |
<!-- directory:end -->

## Exam rules

Remove PrepMeCalc programs before the SAT, the ACT, or any other official test. [Exam rules](docs/EXAM-POLICY.md) links the official policies and lists the programs that need the most care.

### Programs that are not algebraic solvers

We checked the source code of these programs. They only calculate with the numbers, data, or formula you enter. None of them solves an equation for an unknown, factors or simplifies an algebraic expression, or writes an equation for you.

**This is not a list of programs allowed on a test.** No program here is approved by College Board or ACT, and only they decide what is allowed.

<!-- not-solvers:start -->
| Program | Filename | What it does |
|---|---|---|
| Fraction Toolkit | `FRACTION` | Fraction arithmetic and decimal-to-fraction conversion |
| Function Evaluator | `FUNCEVAL` | Puts numbers into a formula you type; never solves or rewrites it |
| Complex Numbers | `COMPLEX` | Arithmetic with two complex numbers |
| Slope Calculator | `SLOPE` | Rise divided by run |
| Transformation Toolkit | `TRANSFRM` | Moves points you enter |
| Coordinate Area | `COORAREA` | Adds up corner coordinates |
| 3D Geometry Toolkit | `GEOM3D` | Volume and surface area from the dimensions you enter |
| Trigonometry Toolkit | `TRIGFUNC` | Trig values of an angle you enter |
| Degree & Radian Converter | `DEGRAD` | Unit conversion |
| Unit Circle Calculator | `UNITCIRC` | Coordinates and trig values of an angle you enter |
| Descriptive Statistics | `DESCSTAT` | Summarizes a data list |
| Standard Deviation | `STDDEV` | Summarizes a data list |
| Quartile Calculator | `QUARTILE` | Summarizes a data list |
| Probability Toolkit | `PROBTOOL` | Multiplies, adds or divides probabilities you enter |
| Permutations & Combinations | `PERMCOMB` | Counting: nPr, nCr and factorials |
| Binomial Probability | `BINOMPRB` | Binomial probabilities from N, P and K |
| Expected Value | `EXPVALUE` | Averages a table of outcomes |
| Percentage Change | `PCTCHNG` | Percent arithmetic from a starting value |
| Unit Converter | `UNITCONV` | Unit conversion |
| Prime Factorization | `PRIMEFAC` | Divides one whole number into primes |
| GCF & LCM | `GCFLCM` | Whole-number arithmetic |
| Divisors Calculator | `DIVISORS` | Lists the divisors of a whole number |
| Remainder Calculator | `REMAINDR` | Whole-number division |
| Scientific Notation | `SCINOT` | Arithmetic in scientific notation |
| Vector Toolkit | `VECTOR` | Vector arithmetic |
| Polar Coordinates | `POLAR` | Coordinate conversion |
| Numerical Derivatives | `DERIV` | Estimates a slope by evaluating the formula you type |
| Numerical Integration | `INTEGRAL` | Estimates an area by evaluating the formula you type |
| Limits | `LIMITS` | Estimates a limit by evaluating the formula you type |
| Riemann Sums | `RIEMANN` | Adds rectangle or trapezoid areas under the formula you type |
<!-- not-solvers:end -->

A program that is missing from this list either finds an unknown value, works with algebra, or was not clear enough to include. For example, `DENSITY` can find a missing mass, and `DISTANCE` simplifies radicals.

## Testing status

"Mathematically Verified" means the finished `.8xp` file was run by this project's own TI-BASIC interpreter and gave correct answers. It does not mean the program was tried on a calculator. Only "Emulator Tested" and "Hardware Tested" mean that, and each needs a [dated record](tests/device-tests.json). See [how testing works](docs/TESTING.md) and [progress](PROGRESS.md).

## Contributing

Bug reports, fixes, and calculator test results are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

## License and credit

Created by **Isaac Tal**. Released under the [MIT License](LICENSE). Build tools are credited in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

PrepMeCalc is not affiliated with or endorsed by Texas Instruments, College Board, or ACT. TI-84 Plus is a trademark of Texas Instruments. SAT is a trademark of College Board. ACT is a trademark of ACT, Inc.
