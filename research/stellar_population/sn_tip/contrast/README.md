# Locked apparent SN–tip arithmetic

[The parent study](../README.md) fixes ten JWST F115W tip measurements and
19 corrected Pantheon+ curves in the same hosts. The [extractor](extract.py)
checks seven input digests before deriving the four artifacts and exact
rational weights. The [Plumb module](contrast.plumb) records the source
hashes and pins those artifacts and the extractor. A locked replay needs
only this directory and the Plumb CLI.

The host value $\overline m_{b,h}^{\rm corr}$ averages the corrected
curves of each supernova, then averages those event means within a host.
NGC 5643 has two curves for each of two events. The other nine hosts each
have one event. The signed statistic is

$$
D=\sum_h w_h(\overline m_{b,h}^{\rm corr}-m_{115,h})
  =+0.029474789843\ldots\ \mathrm{mag}.
$$

The exact moments are $\sum w=\sum wc=\sum wq=\sum w\widetilde q=0$
and $\sum w t=1$. Here $c$ is the printed three-decimal colour, $q$
the applied F444W indicator, $\widetilde q$ the Figure 8 plotted indicator,
and $t$ marks the four responding fields. A common absolute magnitude,
an affine colour term and either filter assignment cancel. Within each
host the SN and tip fields must share a distance for that distance to
cancel. Dimming the tips in the four marked fields reduces $D$.

The extractor solves the five-by-five normal system by rational elimination.
Plumb checks the unrounded moments, positive tip errors,
$\operatorname{diag}(s_h^2)w=X\lambda$ and $\sum s_h^2w_h^2=\lambda_t$.
For any other feasible weights $w+u$, the objective rises by
$\sum s_h^2u_h^2>0$. Assuming independent centroid errors and noiseless
supernovae gives a minimum standard deviation of 0.034473835938 mag.
A proposed 0.03 mag bound conflicts. The domain guard blocks an
eleventh host.

This is conditional arithmetic on existing measurements. The apparent
SN–tip covariance remains unavailable, so the tip-only figure cannot
supply an empirical standard error for $D$.

## Replay

Run in this directory.

~~~sh
export PLUMB_BIN=$(command -v plumb)
scratch=$(mktemp -d)
"$PLUMB_BIN" --offline validate .
"$PLUMB_BIN" --offline check --locked contrast.plumb --out "$scratch/result"
"$PLUMB_BIN" --offline replay "$scratch/result" --target contrast.plumb
~~~

With `PP_INPUTS` pointing to the [pinned Pantheon+ table](../../CROSSWALK.md#replay),
also verify the seven input digests, the regenerated evidence and the two
deliberate mutations. The test re-locks scratch copies after rounding a
weight or changing one curve value. Pass `--plumb` again to check an
additional executable.

~~~sh
python -B extract.py --check
python -B test_certificate.py --plumb "$PLUMB_BIN"
~~~
