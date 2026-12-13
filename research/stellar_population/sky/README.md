# Can one radial gradient explain the assigned abundances?

**In NGC 4258 and NGC 7329, neither monotone direction works on any
single flat disk under the error limits below.** Four stars suffice
for each direction in each galaxy. The check uses only sky positions
and assigned [O/H] in [R22 Table 2](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/table2.tex).
No stellar brightness, distance fit, covariance inversion, metallicity
conversion polynomial, adopted centre, inclination or position angle
is needed.

[R22 Section 3.5](https://arxiv.org/pdf/2112.04510v3#page=21)
describes the assignment using nebular gradients. We test a particular
interpretation of its **output**. Suppose all the assigned values in
one host are a single nonincreasing function of radius from some
centre on a plane. Every set above a given abundance must be convex.
Thus if a star lies inside a triangle of three others, its assigned
value must be at least the lowest of the three. An outward-increasing
function requires the reverse test against the highest of the three.
The same necessary conditions apply to elliptical radii and more
general convex radial contours.

## Four counterexamples

These are zero-based release rows. Each vertex triple is in
counterclockwise order, with right ascension increasing to the right.
The last column is a conservative distance to the nearest edge in an
auxiliary projection, in arcsecond units.

| Host | Interior star | Its [O/H] | Vertex rows | Vertex [O/H] in dex | Edge margin |
|---|---|---:|---|---|---:|
| NGC 4258 | 2447 · A257834 | −0.04 | 2429, 2581, 2436 | −0.02, −0.01, −0.02 | >1.367 |
| NGC 4258 | 2581 · C085 | −0.01 | 2509, 2579, 2551 | −0.23, −0.18, −0.18 | >6.067 |
| NGC 7329 | 2006 · 84624 | +0.18 | 2004, 2030, 2020 | +0.20, +0.20, +0.20 | >10.789 |
| NGC 7329 | 2009 · 160597 | +0.20 | 2019, 2032, 2033 | +0.10, +0.06, +0.10 | >10.694 |

In the first and third rows, even allowing **0.005 dex per entry**
leaves the interior value at least 0.010 dex below every vertex.
The other rows rule out the increasing direction. C085 occurs twice.
These are deterministic witnesses, with no counting of independent
events or test probabilities.

## Projection and position errors

Use a gnomonic chart tangent at $(184.74°,47.3°)$ for NGC 4258 or
$(340.1°,-66.48°)$ for NGC 7329. These directions merely define the
plotting planes. For each sky unit vector $u$, divide its east and
north components by $u\cdot n$, with $n$ the tangent direction.
Multiply by the number of arcseconds per radian.

Why does this say anything about a differently oriented physical disk?
Interior membership is a positive linear combination of the three
rays in homogeneous coordinates. Rescaling any of the four rays by
a positive depth preserves that positive combination after changing
the coefficients. Intersect all four with any plane at positive depths
and the combination weights sum to one, by the plane equation.
Therefore the fourth point is still inside the triangle. A plane
through the observer could not contain three independent sky rays.

Allow each direction to move independently by up to **0.68 arcsec**.
Table 2's footnote mentions about 0.5 arcsec without frame registration.
Neither number is a guaranteed upper bound on the actual error.
On every arc from the printed
directions, $u\cdot n$ exceeds $0.99999^2-0.000004>0.9999$. The local
magnification of the chart along the radial and transverse directions
is $\sec^2\theta$ and $\sec\theta$ respectively, where
$\cos\theta=u\cdot n$. Each projected point can therefore move at most
$\epsilon=0.68/0.9999^2$ in Euclidean distance.

For an edge from $a$ to $b$ and interior point $p$, the Euclidean distance to
its supporting line is

$$
\frac{\det(a-p,b-p)}{\sqrt{(a_x-b_x)^2+(a_y-b_y)^2}}.
$$

Every edge gives more than $1.367>2\epsilon$.
For any linear functional of unit dual norm, its maximum over the
three vertices can drop by at most $\epsilon$ and its value at $p$
can rise by at most $\epsilon$. The original gap in every direction
is at least the radius of the largest centred circle inside the
triangle. Hence containment survives the simultaneous movements,
including rotations of the edges.

## How the examples were found

A separate exact screen uses the printed right ascension and
declination as two affine coordinates. For each host and every
printed abundance level $v$, form the convex hull of all rows with
$z_i\ge v$. Let $g_i$ be the greatest level whose hull contains row
$i$. Among assignments with convex upper level sets in this chart,
the smallest possible maximum change from the printed values is

$$
\frac12\max_i(g_i-z_i).
$$

A point inside the level-$v$ hull cannot lie below $v-E$ if every
change is at most $E$. This proves necessity. The nested hulls define
a function with values $g_i$ at each sample. Subtracting the same
half-gap everywhere attains the bound. This larger class permits a
different contour shape at each level.

[The screen](positions.py) gives **0.010 dex** in the two hosts above
and zero in the other 36 hosts among 2,593 rows. The integer calculation
uses the affine chart only. The four witnesses above separately pass
the spherical check. A zero screen gap establishes neither a common
disk geometry nor a correct physical gradient.

## What this rules out

A nonmonotone final conversion, several calibration sequences within a
host, larger astrometric differences, intrinsic depth, a warp or a
different coordinate assignment could change the conclusion. This is
a discrepancy with the specified reduction. It cannot settle the origin
of the assignments or justify changing the released fits. In particular
[the direct conversion check](../CONVERSION.md) and this one use some
of the same stars. No new cosmological evidence was sought.

## Reproduce

From this directory the self-contained [Plumb module](sky.plumb)
checks the directions, all twelve projected edges, the abundance
gaps, both contradictions, and a refused projection behind the chart.

~~~sh
plumb --offline validate .
plumb --offline check --locked sky.plumb --out result
plumb --offline replay result --target sky.plumb
~~~

There are six expected findings. Each conflict counts two offending
triangles against the necessary count of zero. The receipt body is
`0b3e8e42eeb0d2cfc170050a0ab9b86de46097e11982d57eaa118afa2da56505`
on Plumb 0.4.0 and the study pin. To check the 15 unique source IDs,
positions, labels and abundances, set `R22_INPUTS` to the directory
containing `table2.tex` from the linked release.

~~~sh
python3 -B positions.py "$R22_INPUTS/table2.tex"
python3 -B -m unittest -v test_positions
~~~

Python checks the pinned bytes, extracts the rows, repeats the
projection with unit vectors and tests the convex hull algorithm
against exhaustive subsets. The convexity proof, perturbation
argument and physical interpretation are external to Plumb.
