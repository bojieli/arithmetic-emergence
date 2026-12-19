# Where the estimated radiation goes

The [Fourier cancellation](../../round1315/orientation/report.md) removes one contribution in the prepared source. At scale one, the frozen-source estimate for all open channels falls from 4.2070 × 10⁻⁴ to 1.7433 × 10⁻⁵, a factor of 24.1. Changing either carrier alone changes the estimate by less than 2%. The old case reproduces R1240's total within 10⁻¹⁸ absolute. Halving the radial integration step from .25 to .125 in unscaled coordinates changes the totals by less than 1.7 × 10⁻¹⁰ relative.

| Scale | Case 3 power divided by case 0 | Largest remaining contribution |
|---|---:|---|
| 1 | .04144 | sum frequency, mass .622283 |
| 1.125 | .02608 | sum frequency, mass .622283 |
| 1.25 | .01886 | sum frequency, mass .622283 |
| 1.5 | .02606 | twice the ordinary frequency minus the central frequency, mass .359436 |

Section 6 asks about survival of energy in a region. The free outgoing estimate holds the bound source fixed, ignores the change to the carrier amplitudes and treats the far field as vacuum. Its large suppression is a reason to run the [full evolution](../../round1316/interference/protocol.md). It gives no direct estimate of retention or age accuracy. The [observer check](../../round1318/readout/protocol.md) addresses a separate question from section 11. Does the new preparation still reveal the graph and the two rhythms to an observer?

[Protocol](protocol.md) · All 32 totals (`totals.csv`) · Individual channels (`channels.csv`) · [Calculation](estimate.py)
