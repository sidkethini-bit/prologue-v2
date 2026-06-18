"""Registry of hand-authored library scenes.

Each entry: id, topic, title, prompt, module, cls, score (>90), optional notes.
IDs start at 496 to avoid clashing with the 415 pre-existing library entries.
"""


def S(id, topic, title, module, cls, prompt, score=93):
    return {"id": id, "topic": topic, "title": title, "module": module,
            "cls": cls, "prompt": prompt, "score": score}


SCENES = [
    # ── Geometry ───────────────────────────────────────────────────────────
    S(496, "Geometry", "The Pythagorean Theorem", "scenes.geometry", "PythagoreanScene",
      "Prove the Pythagorean theorem by building squares on each side of a right triangle and checking the 3-4-5 case.", 95),
    S(497, "Geometry", "Area of a Circle", "scenes.geometry", "CircleAreaScene",
      "Show why the area of a circle is pi r squared and work an example.", 94),
    S(498, "Geometry", "Angles in a Triangle", "scenes.geometry", "TriangleAngleSumScene",
      "Demonstrate that the interior angles of any triangle sum to 180 degrees.", 94),
    S(499, "Geometry", "Circumference and Pi", "scenes.geometry", "CircumferencePiScene",
      "Explain circumference, the meaning of pi, and the formula C = pi d = 2 pi r.", 93),
    S(500, "Geometry", "Similar Triangles", "scenes.geometry", "SimilarTrianglesScene",
      "Explain similar triangles and the constant ratio between corresponding sides.", 93),
    S(501, "Geometry", "The Distance Formula", "scenes.geometry", "DistanceFormulaScene",
      "Derive the distance formula from the Pythagorean theorem on the coordinate plane.", 94),
    S(502, "Geometry", "Polygon Interior Angles", "scenes.geometry", "PolygonAnglesScene",
      "Derive the (n-2) times 180 formula for the interior angles of a polygon.", 93),

    # ── Algebra ────────────────────────────────────────────────────────────
    S(503, "Algebra", "Solving Linear Equations", "scenes.algebra", "LinearEquationScene",
      "Solve a linear equation step by step while keeping both sides balanced.", 94),
    S(504, "Algebra", "The Quadratic Formula", "scenes.algebra", "QuadraticFormulaScene",
      "Use the quadratic formula to find the roots of a parabola and match them to the graph.", 95),
    S(505, "Algebra", "Completing the Square", "scenes.algebra", "CompletingSquareScene",
      "Complete the square geometrically to rewrite a quadratic in vertex form.", 93),
    S(506, "Algebra", "Difference of Squares", "scenes.algebra", "DifferenceOfSquaresScene",
      "Show why a squared minus b squared factors as (a+b)(a-b).", 93),
    S(507, "Algebra", "Systems of Equations", "scenes.algebra", "SystemsScene",
      "Solve a system of two equations as the intersection point of two lines.", 94),
    S(508, "Algebra", "Slope-Intercept Form", "scenes.algebra", "SlopeInterceptScene",
      "Explain y = mx + b, the slope as rise over run, and the y-intercept.", 94),
    S(509, "Algebra", "The Laws of Exponents", "scenes.algebra", "ExponentRulesScene",
      "Explain the product, quotient, power, and zero rules for exponents.", 93),
    S(510, "Algebra", "Arithmetic vs Geometric", "scenes.algebra", "SequencesScene",
      "Contrast arithmetic and geometric sequences and their nth-term formulas.", 93),

    # ── Calculus ───────────────────────────────────────────────────────────
    S(511, "Calculus", "The Idea of a Limit", "scenes.calculus", "LimitScene",
      "Explain limits using a function with a hole that still approaches a value.", 94),
    S(512, "Calculus", "Derivative as a Slope", "scenes.calculus", "DerivativeScene",
      "Show the derivative as the limit of secant slopes becoming a tangent line.", 95),
    S(513, "Calculus", "The Power Rule", "scenes.calculus", "PowerRuleScene",
      "State and apply the power rule for differentiating powers of x.", 93),
    S(514, "Calculus", "Area Under a Curve", "scenes.calculus", "RiemannScene",
      "Approximate the area under a curve with Riemann rectangles approaching the integral.", 94),
    S(515, "Calculus", "Fundamental Theorem", "scenes.calculus", "FTCScene",
      "Give the intuition that A'(x)=f(x), linking derivatives and integrals.", 94),
    S(516, "Calculus", "The Product Rule", "scenes.calculus", "ProductRuleScene",
      "Derive the product rule from a growing-rectangle area picture.", 93),
    S(517, "Calculus", "The Chain Rule", "scenes.calculus", "ChainRuleScene",
      "Explain the chain rule as multiplying rates of change along a chain.", 93),
    S(518, "Calculus", "The Derivative of eˣ", "scenes.calculus", "ExpGrowthScene",
      "Show that e^x is its own derivative because slope equals height.", 94),

    # ── Trigonometry ───────────────────────────────────────────────────────
    S(519, "Trigonometry", "The Unit Circle", "scenes.trigonometry", "UnitCircleScene",
      "Use the unit circle to define sine and cosine as the coordinates of a point.", 95),
    S(520, "Trigonometry", "SOH-CAH-TOA", "scenes.trigonometry", "SohCahToaScene",
      "Define sine, cosine, and tangent as ratios of sides in a right triangle.", 94),
    S(521, "Trigonometry", "Sine & Cosine Waves", "scenes.trigonometry", "SineCosineGraphScene",
      "Graph sine and cosine and explain amplitude, period, and their phase shift.", 94),
    S(522, "Trigonometry", "The Pythagorean Identity", "scenes.trigonometry", "PythIdentityScene",
      "Derive sin squared plus cos squared equals one from the unit circle.", 94),
    S(523, "Trigonometry", "Radians", "scenes.trigonometry", "RadiansScene",
      "Define radians via arc length and convert between radians and degrees.", 93),
    S(524, "Trigonometry", "The Law of Cosines", "scenes.trigonometry", "LawOfCosinesScene",
      "Generalize the Pythagorean theorem to any triangle with the law of cosines.", 93),
    S(525, "Trigonometry", "The Tangent Function", "scenes.trigonometry", "TangentScene",
      "Graph tangent, explain its asymptotes where cosine is zero, and its period.", 93),

    # ── Statistics & Probability ───────────────────────────────────────────
    S(526, "Statistics", "Mean, Median & Mode", "scenes.statistics", "CenterScene",
      "Compare mean, median, and mode as different measures of center for a data set.", 94),
    S(527, "Statistics", "Standard Deviation", "scenes.statistics", "StdDevScene",
      "Show standard deviation as a measure of spread using two data sets with equal means.", 93),
    S(528, "Statistics", "The Normal Distribution", "scenes.statistics", "NormalScene",
      "Explain the bell curve and the 68-95-99.7 rule for the normal distribution.", 95),
    S(529, "Statistics", "Probability Basics", "scenes.statistics", "ProbabilityScene",
      "Define probability as favorable over total outcomes using coins and dice.", 94),
    S(530, "Statistics", "The Binomial Distribution", "scenes.statistics", "BinomialScene",
      "Count outcomes of repeated coin flips to build the binomial distribution.", 93),
    S(531, "Statistics", "Law of Large Numbers", "scenes.statistics", "LawLargeNumbersScene",
      "Show a running average of coin flips converging to the true probability.", 93),
    S(532, "Statistics", "Line of Best Fit", "scenes.statistics", "BestFitScene",
      "Fit a line to scattered data and explain correlation and prediction.", 93),

    # ── Linear Algebra ─────────────────────────────────────────────────────
    S(533, "Linear Algebra", "Vectors: Length & Direction", "scenes.linear_algebra", "VectorBasicsScene",
      "Introduce vectors with components, magnitude, and direction.", 94),
    S(534, "Linear Algebra", "Vector Addition", "scenes.linear_algebra", "VectorAddScene",
      "Add two vectors with the tip-to-tail rule and by adding components.", 94),
    S(535, "Linear Algebra", "The Dot Product", "scenes.linear_algebra", "DotProductScene",
      "Define the dot product two ways and connect it to the angle between vectors.", 93),
    S(536, "Linear Algebra", "Scalar Multiplication", "scenes.linear_algebra", "ScalarMultScene",
      "Show how multiplying a vector by a scalar stretches, shrinks, or flips it.", 93),
    S(537, "Linear Algebra", "Linear Combinations & Span", "scenes.linear_algebra", "SpanScene",
      "Build new vectors as linear combinations and explain the span of two vectors.", 93),
    S(538, "Linear Algebra", "Matrices as Transformations", "scenes.linear_algebra", "MatrixTransformScene",
      "Show a matrix transforming the unit square by mapping the basis vectors.", 94),
    S(539, "Linear Algebra", "The Determinant", "scenes.linear_algebra", "DeterminantScene",
      "Interpret the determinant as the area scaling factor of a transformation.", 94),

    # ── Number Theory ──────────────────────────────────────────────────────
    S(540, "Number Theory", "Prime Numbers", "scenes.number_theory", "PrimesScene",
      "Define primes, contrast them with composites, and introduce the sieve.", 94),
    S(541, "Number Theory", "The Euclidean Algorithm", "scenes.number_theory", "GCDScene",
      "Find the greatest common divisor with the Euclidean algorithm of remainders.", 93),
    S(542, "Number Theory", "Modular Arithmetic", "scenes.number_theory", "ModularScene",
      "Explain modular arithmetic as clock arithmetic that wraps around.", 94),
    S(543, "Number Theory", "Divisibility Rules", "scenes.number_theory", "DivisibilityScene",
      "Show quick divisibility tests for 2, 3, and 5 with a worked example.", 93),
    S(544, "Number Theory", "Prime Factorization", "scenes.number_theory", "FactorizationScene",
      "Build a factor tree and state the fundamental theorem of arithmetic.", 94),
    S(545, "Number Theory", "Fibonacci & the Golden Ratio", "scenes.number_theory", "FibonacciScene",
      "Build the Fibonacci sequence and show its ratios approaching the golden ratio.", 94),
]
