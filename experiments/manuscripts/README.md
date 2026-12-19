# Arithmetic and physical laws

[View the article contact sheet](visual-index.jpg)

## Reading order

[Research records and open questions · 实验记录与待解的问题](open-questions.md)

[Is the Universe a Computation? I Simulated Several Universes with GPT-6.3 Astra and 32 GPUs](04-x-article.md) · [中文](zh/article.md) · [PDF](04-x-article.pdf) · [Plain text for X](04-x-article.txt)

The article presents classical models and simulations. The five working manuscripts include derivations and links to the repository evidence. Those evidence links require the original repository layout. The HTML article embeds its own figures and the PDFs can be read separately.

1. [Identifying a finite arithmetic group from unordered local responses](01-arithmetic.pdf) covers the exact result, calibrated measurements, detector loss blinded classification and [active measurements on a running clock](../round1204/probe/report.md).
2. [A sharp propagation speed and the limits of material clocks](02-speed-clocks.pdf) separates the limiting speed theorem, event order and material clock experiments. The forecast comparison uses all twelve held-out runs, archived in measured12.log (`../round1080/forecast/measured12.log`).
3. [Long-lived matter and conditional scalar gravity](03-matter-gravity.pdf) covers the two potentials, spherical simulations, conditional scalar geometry and its observational limit.

4. [Amplitude scaling of approximate rotation charge on odd cyclic field graphs](05-charge-scaling.pdf) develops the finite-time exponent used in Section 3 of the article, including the two-mode formula, numerical controls and limits.

5. [When does reversible exchange give different waves a common speed?](06-exchange.pdf) derives the weak-wave speed, tests the nonlinear feedback and compares [rigid](../round1202/edgeclock/report.md) and [evolving](../round1203/tilt/report.md) clock preparations.

Section 13 of paper 06 compares the [frozen forecast](../round1263/blind/report.md), [weak forcing diagnostic](../round1264/weak/report.md), [linear extrapolation](../round1265/prospective/report.md) and [quadratic extrapolation](../round1266/quadratic/report.md). Section 7 of the article gives the main result. The introductory film illustrates an earlier single disturbance.

## Widescreen edition

The [figure guide](visuals/wide/README.md) maps the charts to their source data. Section 3 includes the [spatial refinement experiment](../round1177/full/report.md). Section 7 includes the [radial comparison](../round1820/finding.md), [longer GPU verification](../round1818/duration/short.md), [reversal prediction](../round1821/finding.md) and [independent analysis of the saved histories](../round1822/audit/finding.md). GPU experiments are stopped. Regenerating the article requires no GPU.

## Experiments added to the article

The article also draws on experiments in the research archive. See [memory](../round1091/memory/report.md), [timing and localization](../round1092/persistence/report.md), [signal discrimination](../round1093/compute/report.md), [local inference](../round1094/observer/report.md), [the joint analysis](../round1095/selection/report.md) and [the alternating follow-up](../round1095/selection/alternate.md). The [commuting controls](../round1099/commute/report.md) extend the limiting speed result in the second paper. Read the primary and exploratory results separately. These working drafts have yet to undergo external peer review or independent replication. The citations give scientific context. No priority claim is intended.

The [seven extra clock figures](clock-gallery.md) follow the 27 article illustrations in the gallery. The evidence behind Section 7 includes the [prepared clock comparison](../round1169/observer/report.md), the [phase-gradient launch](../round1174/prediction/report.md) and the [matched comparison](../round1185/prediction/report.md). The [width and motion study](../round1194/prediction/report.md) and [interval comparison](../round1196/advection/report.md) separate the two changes to the initial envelope. The [figure script](../round1174/prediction/plot.py) reads the measured phases.

Section 3 draws on the [exponent derivation](../round1162/winding/report.md), the [radial scaling study](../round1160/cycles/report.md), [independent site equations](../round1157/odd/report.md) and [mixed wave tests](../round1163/launch/report.md). The [reversible correction](../round1154/dressed/report.md) illustrates the dependence on the measured charge.

Section 7 and the final two film experiments draw on the [feedback test](../round1247/release/report.md) and [clock cycle](../round1244/cycle/report.md). Section 12 of paper 06 covers the [duration sweep](../round1246/adiabatic/report.md), [independent numerical checks](../round1243/audit/report.md) and [feedback-only timing](../round1248/feedbackclock/report.md).

The [delayed-pulse prediction](../round1250/susceptibility/report.md) was tested in the [reduced model](../round1254/echo/report.md) and the [complete interaction](../round1255/nativeecho/report.md).


## Build the articles

The Markdown and PDFs are readable directly. Run these commands from this directory to build the self-contained HTML editions from the checked-in figures.

```sh
python3 build.py 04
python3 zh/build_zh.py
```

Both commands require Pandoc. The English PDF step also expects Google Chrome at its default macOS installation path. The video scripts, figure renderers and historical packaging tools refer to the full working archive. Raw outputs and videos are omitted here. The original experiment identifiers in the papers match the numbered directories one level up.
