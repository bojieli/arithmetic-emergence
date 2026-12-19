# R678. Does the effective quartic add information beyond overlap and harmonic forcing?

**It does in an exploratory reanalysis of R665.** Among the 16 archived rotating clouds, the partial rank correlation of predicted persistence from lower effective quartic energy with E100 retention is .732 after controlling for overlap and near-resonant second-harmonic forcing. Adding the quartic to a linear model trained on the other 15 clouds reduces held-out RMS error from 3.61 to 2.37 percentage points. The two controls are strongly correlated with the quartic. The new matched pairs below test where the forecasts actually disagree.

## Archived observations

Use the [R665 protocol](../../round665/rotation/protocol.md) and all 16 outcomes. Q=−E₄, O is the maximum squared overlap with the 25 translates of the selected R482 direction, and D is minus the squared norm of the near-resonant second-harmonic forcing per cell. Positive rank correlations with retention favor each forecast. Retention is terminal E100 averaged over (9900000,10000000] divided by its median over [30000,40000].

Regress the ranks of Q and the outcome separately on an intercept and the ranks of the controls. Correlate the residuals. For an approximate Freedman–Lane reference, permute the reduced outcome residuals, project out the controls again and recompute the partial correlation. Adding the fitted values before projecting makes no difference. Values below are two-sided add-one tail proportions over 100000 draws at seed 678. Residuals can have unequal variance and leverage. These exploratory comparisons on previously inspected outcomes have no correction for the choice of models or endpoints.

| Outcome | Controls | Partial ρ for Q | Approx. p | Leave-one-out range |
|---|---|---:|---:|---:|
| E100 retention | O | .687 | .00445 | .580–.855 |
| E100 retention | D | .714 | .00273 | .594–.869 |
| E100 retention | O and D | .732 | .00317 | .600–.881 |
| Absolute late E100 | O and D | .700 | .00541 | .581–.864 |
| E50 retention | O and D | .818 | .00051 | .717–.877 |
| E150 retention | O and D | .657 | .01080 | .544–.857 |
| Early E100 alone | O and D | .142 | .625 | −.241–.362 |

Changing the late interval to a million units gives .732 and using a 50000–100000 reference gives .694. The association also appears in absolute terminal energy, which avoids dividing by the post-collapse baseline. Q and D have rank correlation .968. The variance inflation factor for Q is 15.7. Reversing the control order, D has partial rank correlation −.509 conditional on Q and O, opposite its marginal direction. The observations cannot identify a separate causal effect for each term.

## Held-out predictions within the archive

Each regression includes an intercept. Fit on 15 clouds, then predict the sixteenth with all its outcomes excluded. These are post-hoc cross-validation scores. They do not replace the original blind R665 forecasts.

| Linear inputs | RMS error, percentage points | Mean absolute error, points | Held-out rank ρ |
|---|---:|---:|---:|
| Training mean | 5.27 | 4.19 | — |
| O | 3.75 | 3.00 | .759 |
| D | 3.37 | 2.55 | .791 |
| Q | 2.60 | 1.95 | .897 |
| O and D | 3.61 | 2.73 | .738 |
| Q and D | 2.27 | 1.65 | .906 |
| Q, O and D | 2.37 | 1.68 | .912 |

Q reduces absolute prediction errors on 11/16 launches when added to O and D. For absolute terminal E100 the analogous RMS error falls from .439 to .298. Replacing forcing by the full eliminated second harmonic gives nearly identical results, as the R665 driver and response ranks coincide. Replacing raw features by training-only empirical ranks reduces the gain from adding Q, from 3.81 to 3.10 points. A quadratic in Q alone yields 1.57 points RMS but weaker held-out rank ρ=.800. The appearance of improved numerical fit should be retested on new cases. Full diagnostics are in exploratory.txt (`exploratory.txt`), extra.txt (`extra.txt`) and heldout.txt (`heldout.txt`).

## Prospective pairs

R678 fixes six pairs with no R678 outcome input. predictions.csv (`predictions.csv`) SHA-256 is `aa8ab3b1349929cc11e45d7631cba65456af294a1162263ddee7f24a17a881aa`. Draw 300000 complex Gaussian orientations from the same five-dimensional family as R665 and search six quartic bands for opposing differences, limiting the difference in gradient norm to .035. Keep initial Gaussian W70 E14, noise seed 649 and all integration settings fixed. Prelaunch rank and input checks are in frozen.sha256 (`frozen.sha256`). An A win means higher retention. Every A has lower E₄ by .094–.110 and larger drive by .00154–.00211. B also has lower bare quartic and lower eliminated second-harmonic power. The [protocol](protocol.md) requires at least five of six A wins and positive mean for directional support. Even then a one-sided fair-sign reference falls below .05 only at six of six. This reference is descriptive for deliberately selected pairs.

### Symmetry check after freezing

The R665 overlap counted translations only. A quarter turn of the native coordinates (x,y,z)→(y,−x,z−xy) preserves the actual stiffness exactly. It maps the selected direction into a different translation orbit. Including both gives 50 distinct directions after removing overall phases. This construction requires no time reversal. See [expanded.py](expanded.py) for checks against the 125-site matrix and orbit.txt (`orbit.txt`) for the wider point-symmetry check. This search does not classify every quartic minimum.

This distinction changes the interpretation of the **already frozen** pairs. The original overlap favors B in all six. The expanded overlap favors A in the first four, B in the last two. For R665 the partial correlation remains .740 with the expanded overlap and D as controls. Including Q reduces the linear RMS error from 3.35 to 2.43 percentage points. [R681](../../round681/rotation/report.md) independently freezes four more pairs opposing both versions of overlap. The two panels use the same bank and their selections are disjoint.

| Pair | E₄ A / B | O25 A / B | O50 A / B | Drive A / B |
|---|---:|---:|---:|---:|
| 1 | 0.3712 / 0.4649 | 0.673 / 0.775 | 0.830 / 0.775 | 0.00896 / 0.00742 |
| 2 | 0.4091 / 0.5161 | 0.621 / 0.736 | 0.815 / 0.736 | 0.01003 / 0.00818 |
| 3 | 0.4674 / 0.5768 | 0.560 / 0.673 | 0.773 / 0.673 | 0.01148 / 0.00976 |
| 4 | 0.5071 / 0.6137 | 0.577 / 0.677 | 0.737 / 0.677 | 0.01250 / 0.01065 |
| 5 | 0.5813 / 0.6917 | 0.477 / 0.597 | 0.539 / 0.597 | 0.01466 / 0.01254 |
| 6 | 0.6313 / 0.7414 | 0.474 / 0.587 | 0.531 / 0.587 | 0.01547 / 0.01372 |

## Files

From this directory run `python3 explore665.py`, `python3 extra.py` and `python3 orbit.py` with NumPy and SciPy. The R665 archives and R649 implementation are dependencies. `python3 validate.py` verifies the frozen input hashes, headers, orientation, matching diagnostics and noise. `python3 prepare.py` regenerates inputs. Run `python3 score.py` when all 12 R654-format histories are available. It refuses partial panels. rehearsal.txt (`rehearsal.txt`) is a scoring test using R665 data only. The prelaunch report does not contain prospective outcomes.
