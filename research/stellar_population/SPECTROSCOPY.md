# Can an independent abundance measurement rescue the test?

**Two weighted abundance differences are enough to cancel a common
linear dependence on true abundance.** Choose the stellar weights using
spectra before measuring the brightness contrast. The design works even
when individual abundances differ from their assignments in different
directions. It requires the spectra to trace the same physical
abundances as the stellar law. No such measurements are used here.

For the weak [eleven-galaxy example](AFFINE.md), even a 0.0025 dex
error on each new difference permits identical results under both
explanations. At 0.001 dex the brightness contrast still needs very
high precision. The calculation below gives a required measurement,
with no presumption that the precision or the model is attainable.

## Choose weights without looking at the outcome

Use the [same 515 stars and host shares](AFFINE.md#a-contrast-using-every-star)
and the same transfer from the old fit. Each new spectrum should be
independent of the brightness noise. Keep membership, periods and
colours fixed. Let $z_i$ be the assigned abundance and $x_i$ its true
value. Assume $|x_i-z_i|\le0.015$ dex as a stress test. The perturbations
may now differ even within one galaxy. The old fit stays fixed.

Construct two signed differences of means $w_-$ and $w_+$.
The [weight table](spectral_weights.csv) gives the original zero-based
stellar row, host code, sign and the two positive numerators. Multiply
the numerators by the sign and divide by `left_den` or `right_den`
in the [native module](spectroscopy.plumb.in). Both have the same
positive shares on the nine target galaxies and negative shares on
the two controls. Each star has at least 5% of its equal within-host
share. For these two contrasts, increase the maximum individual weight
from $1/30$ to $1/20$ of its side. Minimize each sum of squared weights
under those limits, using the same exact multiplier check as before.

$$
 w_\pm^T(1,p,k)=0,\qquad
 w_\pm^T z=\pm0.040\ \mathrm{dex},\qquad \|w_\pm\|_1=2 .
$$

Here $p$ is log period and $k$ is colour. The true spectroscopic
contrasts $d_\pm=w_\pm^T x$ differ from the assigned contrasts by at most
0.030 dex. Thus $d_-\le-0.010$ and $d_+\ge0.010$ dex.

Measure these **two contrasts**, which need not use independent stars.
Write the readings as $m_\pm=b(d_\pm+\epsilon_\pm)$ with a common,
unknown $b>0$. Any additive zero point common to the individual spectra
already cancels. Bound both remaining errors by $E<0.010$ dex in true
abundance units. A bound on the instrument's scale or an error model in
true units is essential to interpret a nonzero $E$.

If the readings fail to bracket zero, stop. The model or error guarantee
has failed. Otherwise set

$$
 \lambda=\frac{-m_-}{m_+-m_-},\qquad
 w=(1-\lambda)w_-+\lambda w_+ .
$$

This preserves the signs, both normalizations, all host shares and both
linear moments. The unknown scale cancels. The residual is
$w^T x=-(1-\lambda)\epsilon_- -\lambda\epsilon_+$, of magnitude at most
$E$. For example, readings of $-0.027$ and $0.053$ at unit scale give
$\lambda=27/80$. True differences of $-0.028$ and $0.052$ then leave
$-0.001$ dex.

**When is one number enough?** For a common unknown offset in each
galaxy, $d_\pm=\pm0.040+\Delta$, with the same $\Delta$ in both.
An independent measurement of the weighted offset $\Delta$ on the
assigned scale suffices. For arbitrary individual offsets, one fixed
linear measurement $m=v^T x$ cannot in general determine a nonzero
comparison $w(m)$ with exactly zero abundance moment. In an open set,
perturbations in the kernel of $v^T$ leave $m$ unchanged, so $w(m)$
would have to be proportional to $v$. For nonzero $m$, exact cancellation
then makes $w(m)$ zero. This argument concerns weights chosen from linear
spectral measurements alone. More elaborate joint fits can have other
identifiability conditions.

## How accurate must the spectra be?

Let $Y_i$ be a geometric distance modulus minus an intensity-mean F160W
magnitude. Under either fit, allow a free intercept, common period and
colour slopes, a common abundance slope of magnitude at most $\Gamma$,
and other biases of magnitude at most $B$ in each host. Each model
may choose its own values. For error-free spectra no slope limit is
needed. We exclude nonlinear abundance terms and changes in selection.

The rival's mean $w^T Y$ is at most $2B+\Gamma E$. Under the force
it is at least $A-2B-\Gamma E$ because every interpolated choice
preserves the host shares and positivity. Here $A=4.11C/W$ from the
[response calculation](AFFINE.md#why-this-reaches-the-least-favourable-signal).
The guaranteed gap is

$$
 G(E)=A-4B-2\Gamma E .
$$

Assume centred Gaussian brightness errors conditional on the spectra,
each with marginal standard deviation at most $\sigma$ and arbitrary
correlations. Set the rejection threshold to
$2B+\Gamma E+2\sigma z_{0.995}$, where $z_p$ denotes the standard normal
quantile. For $G(E)>0$ the exact requirement at size 0.005 and at least
90% power is

$$
 2\sigma(z_{0.995}+z_{0.90})\le G(E).
$$

For sufficiency use $\|w\|_1=2$. For necessity use the attainable
32-host step at the fixed $C$. Let $s_i=1$ on targets and $-1$ on
controls. Give both fits slope $\Gamma$. Under the force take
$x_i=z_i-s_i E/2$ and host bias $-s_iB$. Reverse the perturbations for
the rival and add an intercept $A/2$. Both spectral readings can now
equal their assigned differences. Every stellar mean differs by
$s_iG(E)/2$. The allowed common noise $s_i\sigma Z$ for one standard
normal $Z$ makes the optimal test for this pair exactly the scalar
Gaussian test above. If $G(E)\le0$, scale down both the abundance offsets and
host biases until all means agree. This converse allows correlated hard spectral errors.
It uses no probability distribution for those errors.

At $C=0.0146$ mag in the broad alternative family, $B=0.003$ mag and
$\Gamma=0.2$ mag/dex the critical $E$ lies between 0.0024995422 and
0.0024995424 dex. The shift has a numerical witness. Its automatic
baseline comparison remains unresolved. At $E=0.001$ dex the gap is
just 0.599817 millimagnitudes (mmag) and the limiting brightness
standard deviation is 0.077749 mmag per star. These are experimental
requirements for this point and these errors.

## If spectroscopy has random error

The preceding calculation needs a simultaneous hard bound. As a
separate example, let each stellar abundance have centred independent
Gaussian noise with standard deviation at most 0.0010559 dex and no
other error, independent of the brightness data. The two contrasts
overlap. Their norms are below 0.18886633 and 0.27207928. A union bound
over both tails of both contrasts gives $|\epsilon_\pm|\le0.001$ dex
simultaneously with probability at least 0.999 since
$z_{0.99975}<3.48075641$.

Allow 0.001 failure probability in both size and power budgets. Use
$z_{0.996}$ in the rejection threshold and $z_{0.901}$ for power.
Their sum is below 3.93934039. Under arbitrary Gaussian correlations
among brightness errors, 0.07613 mmag per row suffices. Under independent
brightness errors 0.55962 mmag suffices, using 0.27207928 in place of
2 in both threshold and noise bound. These sufficient numbers have
no optimality claim. A failed bracketing check is inconclusive.

[The 2,662-star power ceiling](FULL_INFORMATION.md) remains even with
perfect spectra in this example. Its difficult pair has identical
abundances. Independent measurements of those abundances alone add no
information about which member of that pair generated the data.

## Which abundance is measured?

[R22 Section 3.5](https://arxiv.org/pdf/2112.04510v3#page=21) and
[Appendix C](https://arxiv.org/pdf/2112.04510v3#page=62) describe
radial fits to ionized gas in the host, using oxygen and hydrogen line
ratios. They include a shared calibration term in the magnitude
covariance. A common shift of the diagnostic scale cancels here. A
radial error, a change in diagnostic shape, or a difference between the
stars and their local gas can survive. An average gas spectrum need
not give a weighted mean of individual logarithmic stellar abundances.
The [assigned-coordinate checks](COINCIDENCE.md#the-source-of-the-equalities)
give no hard per-star or differential error bound. Testing the design
would require either stellar measurements or a validated model
transferring the spectrum to these exact weighted abundances.

## Reproduce

Use the [pinned R22 and Pantheon+ inputs](README.md#sources-and-replay)
from this directory.

~~~sh
python -B -m unittest -v test_affine test_spectroscopy
work=$(mktemp -d)
python -B spectroscopy.py "$R22_INPUTS" "$PP_INPUTS" "$work" --source "$PLUMB_SOURCE" --plumb "$PLUMB_BIN"
python -B spectroscopy.py "$R22_INPUTS" "$PP_INPUTS" "$work" --source "$PLUMB_SOURCE" --plumb "$PLUMB_BIN" --replay
~~~

[The runner](spectroscopy.py) first verifies the projection and
response bounds. Plumb then checks both weight lists, all moments, norm
bounds, an interpolation example, numerical margins, a conflict at
0.0025 dex and a refusal on unbracketed inputs. Exact weight recovery,
quantile bounds and the general interpolation and testing arguments
remain external. [The independent tests](test_spectroscopy.py) include
arbitrary perturbations, a common change of scale, errors on both
spectral contrasts and the indistinguishable pair. No new star has
been observed or tested.
