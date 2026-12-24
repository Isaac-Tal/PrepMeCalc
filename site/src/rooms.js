// One entry per section: its colours, its words, and what each scroll step says.
// `bg` is the painted room, `ink` the text on it, `shade` the colour of shadows in it.

export const HOME = { bg: '#c9d3c3', ink: '#17202b', shade: '#5d6b5c', fit: 6.15 };

export const ROOMS = [
  {
    slug: 'algebra', category: 'Algebra', name: 'Algebra', lines: ['Algebra'], fit: 3.96, launcher: 'ALGEBRA', scene: 'algebra',
    bg: '#2446a0', ink: '#f7f4ea', shade: '#0d1f57',
    home: 'Solve, factor, simplify.',
    intro: 'Fifteen programs that solve, factor and simplify. Keep scrolling and the loose pieces will turn into the quadratic formula.',
    steps: [
      { h: 'Any quadratic', p: 'Three numbers, <i class="a">a</i>, <i class="b">b</i> and <i class="c">c</i>, decide everything about it.' },
      { h: 'Divide by <i class="a">a</i>', p: 'Now <i>x</i>² stands alone. Send the constant to the other side.' },
      { h: 'Complete the square', p: 'Add the same piece to both sides, chosen so the left side folds up neatly.' },
      { h: 'Fold it', p: 'Three terms on the left become one square.' },
      { h: 'The quadratic formula', p: 'Take the root and <i>x</i> is free. On your calculator, all of this is one program.', prog: 'QUAD' },
    ],
  },
  {
    slug: 'coordinate-geometry', category: 'Coordinate Geometry', name: 'Coordinate geometry', lines: ['Coordinate', 'geometry'], fit: 5.63, launcher: 'COORD', scene: 'coordinate',
    bg: '#0d5c5a', ink: '#f3efe0', shade: '#04302f',
    home: 'Lines, circles and where they meet.',
    intro: 'Ten programs for lines, circles and parabolas. The grid is about to lie flat, so you can put something on it.',
    steps: [
      { h: 'Two points make a slope', p: 'From (−3, −2) to (3, 1), the line climbs 3 while it runs 6. The slope is ½.', prog: 'SLOPE' },
      { h: 'Turn it a quarter', p: 'A perpendicular line has slope −2: flip the fraction, change the sign. The two lines cross at (1, 0).', prog: 'PARAPERP' },
      { h: 'Stay four away', p: 'Every point exactly 4 from (1, 0) sits on (<i>x</i> − 1)² + <i>y</i>² = 16.', prog: 'CIRCLEEQ' },
      { h: 'Lift the page', p: 'Raise each point by its squared distance from the center. The circle turns out to be one level slice of a bowl.', prog: 'PARABOLA' },
    ],
  },
  {
    slug: 'geometry', category: 'Geometry', name: 'Geometry', lines: ['Geometry'], fit: 5.11, launcher: 'GEOMETRY', scene: 'geometry',
    bg: '#e2a32b', ink: '#1d2430', shade: '#8a5a08',
    home: 'Shapes, solids and missing sides.',
    intro: 'Thirteen programs for triangles, polygons, circles and solids. This one has twelve faces, and it opens.',
    steps: [
      { h: 'Surface area is a flat problem', p: 'Unfold a dodecahedron and it is twelve regular pentagons. Find one, multiply by twelve.', prog: 'REGPOLY' },
      { h: '9 + 16 = 25', p: 'The blocks on the two short sides fill the square on the long side, with none left over.', prog: 'RTTRI' },
      { h: 'One, two, three', p: 'A cone, a ball and a can with the same width and height. Their volumes are exactly 1 : 2 : 3.', prog: 'GEOM3D' },
    ],
  },
  {
    slug: 'trigonometry', category: 'Trigonometry', name: 'Trigonometry', lines: ['Trigonometry'], fit: 6.77, launcher: 'TRIG', scene: 'trigonometry',
    bg: '#e7a9a4', ink: '#3b0f1c', shade: '#a45a5c',
    home: 'One spiral, seen three ways.',
    intro: 'Seven programs for angles, triangles and waves. They all come from this one spiral. Walk around it.',
    steps: [
      { h: 'From the end, a circle', p: 'Turn by an angle <i>θ</i>. The height is sin <i>θ</i> and the reach across is cos <i>θ</i>.', prog: 'UNITCIRC' },
      { h: 'From the side, sine', p: 'Let the angle run along the axis and the height draws a wave.', prog: 'TRIGWAVE' },
      { h: 'From above, cosine', p: 'The same spiral and the same wave, a quarter turn ahead.', prog: 'TRIGFUNC' },
      { h: 'Both at once', p: 'Sine on the wall, cosine on the floor. Two shadows of one curve.' },
    ],
  },
  {
    slug: 'statistics', category: 'Statistics', name: 'Statistics', lines: ['Statistics'], fit: 4.72, launcher: 'STATS', scene: 'statistics',
    bg: '#a9c6d9', ink: '#14233f', shade: '#55768f',
    home: 'Three hundred numbers, put in order.',
    intro: 'Nine programs for averages, spread and lines of best fit. Here are three hundred measurements, on their way down.',
    steps: [
      { h: 'Raw data', p: 'Three hundred numbers on the floor. Nobody can read this.', prog: 'DESCSTAT' },
      { h: 'Sort it', p: 'Put equal values in the same column and a shape appears.', prog: 'QUARTILE' },
      { h: 'One standard deviation', p: 'In a normal distribution, about 68% of the data sits within one standard deviation of the mean. Those are the orange ones.', prog: 'ZSCORE' },
      { h: 'Two variables', p: 'Give each point a second number and look for a line. The best one keeps the squared misses as small as they can be.', prog: 'LINREG' },
    ],
  },
  {
    slug: 'probability', category: 'Probability', name: 'Probability', lines: ['Probability'], fit: 5.36, launcher: 'PROB', scene: 'probability',
    bg: '#b5382c', ink: '#fbf1e2', shade: '#5f120c',
    home: 'Every way two dice can land.',
    intro: 'Five programs for chance, counting and two-way tables. Seventy-two dice are in the air. That is every way a pair can land.',
    steps: [
      { h: 'All 36 outcomes', p: 'One row for each value of the first die, one column for each value of the second. No pair repeats.', prog: 'PERMCOMB' },
      { h: 'Stack them by total', p: 'Seven comes up six ways, more than any other total. Its probability is 6 out of 36, or 1 in 6.', prog: 'PROBTOOL' },
      { h: 'Now you know something', p: 'Say the first die is a 6. Only six outcomes are left, and three of them total 10 or more. The chance is now one half.', prog: 'TWOWAY' },
    ],
  },
  {
    slug: 'rates', category: 'Percentages, Rates & Financial Math', name: 'Percent & rates', lines: ['Percent', '& rates'], fit: 3.93, launcher: 'RATES', scene: 'rates',
    bg: '#a8cdb4', ink: '#12322b', shade: '#527c66',
    home: 'What eight percent does in thirty years.',
    intro: 'Twelve programs for percent, interest, mixtures and speed. Each coin here is ten dollars. Start with ten of them.',
    steps: [
      { h: 'Simple interest', p: 'Eight percent of the first $100, every year. After 30 years you have $340.', prog: 'SIMPLINT' },
      { h: 'Compound interest', p: 'Eight percent of whatever is there. The same $100 becomes $1,006.', prog: 'COMPINT' },
      { h: 'Now run it backward', p: 'Half-life takes away half each time. 64, 32, 16, 8, 4, 2, 1.', prog: 'HALFLIFE' },
    ],
  },
  {
    slug: 'sequences', category: 'Sequences & Number Theory', name: 'Sequences & numbers', lines: ['Sequences', '& numbers'], fit: 5.67, launcher: 'SEQUENCE', scene: 'sequences',
    bg: '#4f2547', ink: '#f8e6d6', shade: '#220a1e',
    home: 'Sieve the primes out of a hundred.',
    intro: 'Nine programs for sequences, series, primes and remainders. Here are the whole numbers from 1 to 100.',
    steps: [
      { h: 'One to one hundred', p: 'Some of these can be built by multiplying smaller ones. Push those down.', prog: 'DIVISORS' },
      { h: 'Multiples of 2, then 3', p: 'About two thirds of the board is gone in two passes.', prog: 'REMAINDR' },
      { h: 'Then 5, then 7', p: 'You can stop there, because 11 × 11 is past 100. The 25 still standing are prime.', prog: 'PRIMEFAC' },
      { h: 'Half, and half again', p: '½ + ¼ + ⅛ + … never runs out of pieces, and never fills more than one block.', prog: 'GEOSER' },
    ],
  },
  {
    slug: 'advanced', category: 'Advanced Mathematics', name: 'Advanced', lines: ['Advanced'], fit: 5.22, launcher: 'ADVANCED', scene: 'advanced',
    bg: '#343c44', ink: '#eee9dd', shade: '#0f1418',
    home: 'Rectangles, spun into a vase.',
    intro: 'Ten programs for calculus, matrices, vectors and conics. This vase is an integral. Take it apart to see.',
    steps: [
      { h: 'Start with a curve', p: 'It is the outline of the vase, laid against its axis.', prog: 'DERIV' },
      { h: 'Fill it with rectangles', p: 'Eight of them, for now. Their total is a Riemann sum.', prog: 'RIEMANN' },
      { h: 'Spin them', p: 'Each rectangle sweeps out a disc. Add the discs and you have a volume.', prog: 'INTEGRAL' },
      { h: 'Let them get thin', p: 'More discs, smaller error. In the limit the steps disappear.', prog: 'LIMITS' },
    ],
  },
];

export const bySlug = Object.fromEntries(ROOMS.map((r) => [r.slug, r]));
