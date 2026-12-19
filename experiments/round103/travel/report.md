# How quickly do the operands reach the receiver?

The first disturbance arrived exactly as the graph predicts. **Reliable multiplication was confined to the nearest separation within this record.** We held the N400 driven background, detector and inputs of R102 fixed while moving the finite plates to w = ±5, ±10, ±20 and ±40. Each distance has 200 active trials and 88 omitted-input controls. These are deterministic tests across the same eight phases.

## Independent propagation test

Let m = |w|/5. A single update changes w by at most five sites. Before m updates after A, the field at w = 0 must therefore remain unchanged when A is omitted. At update m the only possible path consists of m long hops normal to the plates, each with coefficient h². At a receiver point with relative coordinates x and y, the predicted change is

Δu = 0.80 (−1)^(x+y+5m) cos[2π(5ax+y)/25] h^(2m).

The fastest path never uses the on-site nonlinear term. Consequently this first change must be identical whether B is present or absent. Here an omitted input differs from an input encoding the digit zero.

We compared unrounded readings from four runs at the same phase. All 6.5 million pre-arrival site and time comparisons gave exact equality in both A contrasts. The largest absolute residual at first arrival was 2.36 × 10⁻¹⁴. The mixed difference (uAB − u∅B) − (uA∅ − u∅∅) at arrival never exceeded 2.85 × 10⁻¹⁴. All force-window flags were clear. These results check the implemented finite propagation bound. The bound is imposed by the update rule and does not demonstrate Lorentz symmetry.

## Product test

Round the 500 recorded readings to multiples of 2⁻²⁴, then apply the R102 threshold 10⁻⁸ and two successive matching decisions. The m = 1 rounded readings agreed with R102 at every sample. With m = 1 the receiver recovered 200 of 200 products at lags 3–15 after A. With m = 2 it recovered 160 at lags 9–22. At m = 4 and 8 it recovered none. All 440 missed trials were abstentions. All 352 omission controls stayed silent. No declaration preceded m + 2 ticks.

The 34-frame record includes the hidden onset and therefore leaves only 17–24 updates after A. This test does not distinguish delay beyond that window from weak or distorted mixing. Extending the window requires widening the exact causal patch. A longer test should compare the mixed amplitude with the largest omission response before changing precision or threshold.

## Reproduction

Run `python3 run.py` with the four local binary files and logs and `../../round102/trigger/400.bin`. Each trial contains 34 frames of 502 little-endian doubles. Only the first 500 per frame enter this test. For fresh acquisition use `sh launch.sh d` with d equal to 5, 10, 20 and 40.
