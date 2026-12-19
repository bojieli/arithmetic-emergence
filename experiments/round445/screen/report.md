# R445 — Screening removes weak binding on the continued rev branch

**The unit-coupling benchmark loses the J38 and J44 segment. Stronger objects survive as stationary solutions.** At the first binding crossing the radial fixed-charge test passes but a y-dependent mode grows exponentially. At larger J the tested transverse blocks become positive. At half the benchmark mass, two local potentials with identical vacuum Hessians disagree about whether J38 can disperse completely into free waves on energy grounds.

## Model and limits

R406 rev, d=3, reduced Y,u radial profiles, no pin, uniform exterior Y→1, u→0. Added a local potential depending on s=⟨X²⟩ over the internal cell, equal to mean(Y²+u²) on the rotating profile. For μ=f × 0.2536√0.1291940014 the curvature along ρ=√s at ρ=1 is μ². The R436 unit-coupling convention fixes f=1 as a benchmark. f=0.5 tests sensitivity.

* Mass-only W=μ²(√s−1)²/2.
* Radial CW W=μ²[s²(log s−1/2)+1/2]/8.

These are classical interventions. The second extends a one-loop flat-ray shape through field space by assumption. They omit angular corrections, kinetic corrections, nonlocal terms and possible additional couplings. Neither simulates a full quantum theory. The neutral boundary uses the Yukawa Robin coefficient 1/r+μ. The radial Hessian includes both 2W' I and 4W''XXᵀ/N. The rank-one term vanishes on nonzero y-momentum.

## Continuation

E=mJ tests dispersal into linear waves at fixed J, with m=0.415627. Fold denotes dJ/dω=0. J increases as ω decreases from the fold into the bound segment. Numbers from h=.0625, R=200 for f=1 and R=400 for f=.5.

| W | f | J fold | J at E=mJ | ω at E=mJ | rms |
|---|---:|---:|---:|---:|---:|
| mass | 1 | 57.877 | 60.017 | .387221 | 10.56 |
| CW | 1 | 56.768 | 58.986 | .387575 | 10.69 |
| mass | .5 | 36.186 | 38.560 | .412651 | 31.38 |
| CW | .5 | 35.890 | 38.219 | .412547 | 30.97 |

Both weak and strong sides were continued across the fold by stepping in frequency. At the binding crossing the radial amplitude Hessian has one negative direction before fixing J and zero afterward. On the higher-ω side of the fold one constrained negative direction remains. At the fold itself numerical signs are unreliable. Inertia via block LDL elimination and a rank-one Schur complement tests the constrained direction. The slope calculation and constrained inertia share a Hessian, so agreement is expected.

The f=0 control at J=38.395782 gives E=15.7023473, ω=.394591508 at h=.0625, versus R406 15.702349 and .394592. At f=1 the mass-only binding threshold progresses 59.99680 → 60.01283 → 60.01683 for h=.25,.125,.0625. Doubling R to 400 at h=.25 leaves the binding charge unchanged at printed precision. For half mass, doubling R to 800 moves the mass-only fold by 0.0000022. In checks.txt, finite-difference energy and Hessian errors are below 3×10⁻⁸, and dJ/dω agrees with direct centered perturbations to relative 2×10⁻⁸. See refine*.txt for residuals. A fold does not exclude disconnected branches.

## Same vacuum spectrum, opposite binding verdicts

Fixed charge tests at f=.5 and h=.125, R=400 give

| J | mass 1−E/(mJ) | CW 1−E/(mJ) |
|---|---:|---:|
| 38.395782 | −0.00002991 | +0.00003500 |
| 44.477068 | +0.001752 | +0.001999 |

At J38 the signs survive h=.25 and R=800 (−0.00002971, +0.00003524). Both profiles have constrained radial amplitude index zero. The negative sign permits free dispersal energetically, without establishing actual decay. This example was selected after the thresholds were known. Both W have the same minimum and curvature yet differ away from the vacuum. The effect is much larger than discretization error and small enough to be sensitive to omitted physics.

## Transverse test

At f=1 the y=1 block of the co-rotating Hessian has index one at the binding edge and at ω=.37. At h=.125, R=200, two shift-invert probes agree on real growth rates

| W | E=mJ | ω=.37 | J at static index 1→0 | ω at static index change |
|---|---:|---:|---:|---:|
| mass | .03092 | .05583 | 100.78 | .335213 |
| CW | .02612 | .05452 | 99.34 | .334039 |

Eigenpair residuals <10⁻¹². The h=.25 rates for mass are .03107 and .05583. At h=.25 the static edges are 100.73 and 99.29, unchanged to printed precision by doubling R. At ω=.30, J=177.14 and 168.40, both y=1,2 indices vanish. At half mass the y blocks are positive at the binding crossing. Following that crossing down from f=1, the first y=1 index change occurs near f=.8852 for mass and .8983 for CW, compared with .8846 and .8977 at h=.25. This is a static threshold. The scans do not establish a growth rate everywhere between samples. They do not test all internal sectors or prove nonlinear stability. R456 is independently pursuing those sectors.

## Replay

From this folder on cloudml3 with NumPy and SciPy run, in order,

    sh run.sh
    sh refine.sh
    sh cross.sh
    sh edge.sh
    sh onset.sh
    OPENBLAS_NUM_THREADS=1 python3 checks.py
    OPENBLAS_NUM_THREADS=1 python3 match.py

base.py copies R412 radial.py, cell.py takes its transverse matrices. Scripts use at most five simultaneous single-thread CPU workers. All 16 binding-point NPZ profiles and result tables copied locally. The long refinement SSH wrapper returned 255, but all 68 expected rows and 16 profiles were present and checked, with subsequent jobs successfully reusing the profiles. No job remains queued.
