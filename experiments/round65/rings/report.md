# Compact completion by rectangular routing cycles

With a sufficiently large core and a moving coupling switch, one-edge routing passed all 24 axial and body-diagonal trials. The small-core and constant-coupling groups had zero strong passes. The controller extends nearly halfway around the periodic grid in each of two coordinates.

## Scope

Can one restrict the controller to a bounded region, keep one real field and require every routed value to move at most one microscopic edge? The [R63 boundary closure](../../round63/localgate/report.md) allowed jumps up to 74 cells. [R64](../../round64/counterflow/report.md) supplied a second field for compensating traffic. This experiment uses the original single field with a separate matched measurement pilot. It pays for the return traffic using the ordinary exterior sites. No extra propagating state or long routing jump is needed. There is still a global experimental design, prescribed center and externally chosen gates.

The graph and nonlinear wave law are R63's. The reference receives the same switched symmetric bonds as the signal, without routing. At the start of each ten-tick operation use the predicted center rounded to the nearest visible site. At this same fixed center take a routing cube of half-width R cells and a switch ball of physical radius S. The switch removes only the nearest bonds whose endpoints are both in the ball. At S=0 no bond changes. The fifth-power stencil always remains active. The twelve powers use the same [direction tables](routes.py). Each slot lasts 15 ticks and one tick is .2 in physical time. The [protocol](preregister.md) fixes all cases and score thresholds.

## Exact construction

Use coordinates $(u,v,w)$ relative to the ball center, cyclically rotated to place the instructed axis first. The microscopic command at each layer depends only on the **absolute** transverse residues modulo five. The [audit](audit.py) verifies the following decomposition for all 40 signed-power layers, including padding, over every residue pair.

1. A given transverse column can be idle or point entirely forward or backward along the instructed axis.
2. Every remaining command lies in a closed transverse cycle of length at most 12 and coordinate extent at most three. The transverse projection closes in the integer grid before taking a spatial quotient.

Within the core cube retain each transverse cycle wholly inside and idle the entirety of each cut cycle. For axial columns in the core, fix $w$ and the column coordinate $v_0$. Put $d=|v_0|$, $s=\operatorname{sign}(v_0)$ with $s=1$ at zero, and $A=2R+1-d$. Close the column with the perimeter of the rectangle

$$-A≤u≤A,\qquad d≤s v≤A.$$

Orient the edge at $v=v_0$ in the prescribed axial direction. This carries the original traffic through the core, turns outside each end and returns with opposite axial direction at $v=sA$. For fixed side and w, increasing d strictly raises the inner edge and shrinks the remaining three sides. Perimeters are disjoint. Opposite sides share no sites by assignment of zero. Transverse cycles stay inside the core while all new segments are outside. Every other point idles.

The perimeters define simultaneous one-edge permutations with no need to traverse an entire rectangle in one tick. Every individual signal moves one edge or stays put. Each visible move lifts to the right graph edge by adding $3x×e$ to the internal vector modulo five. This is bijective on each complete fiber. A full visible orbit need not close the counter after one circuit. Bijectivity requires only a permutation of the fibers and an invertible map on each.

The [GPU formula](ring.cu) recovers a candidate inner coordinate from a point by $d=\min(|v|,2R+1-\max(|u|,|v|))$. It excludes negative d and the negative-side duplicate at zero. The CPU audit independently enumerates perimeters and checks the formula on every projected point of the 150 by 150 periodic square for both directions and both R values. The virtual support bound $|u|,|v|≤2R+1$, $|w|≤R$ varies by active axis. R=36 occupies at most 147 × 147 × 73 sites of the 150³ grid per layer, with potential offsets up to 14.6 units on a coordinate. R=24 reduces this box to 99 × 99 × 49. Bounded support need not be small on the simulation torus.

## Limits of exactness

The local and global maps agree on every source in the concentric cube of half-width $R-3$. In R=36 this includes the nominal six-unit detector around the center of the operation at its start. The packet subsequently moves. Agreement of single routing layers alone does not guarantee terminal agreement of the evolving fields. In particular, long-step differences reach five cells and the switched ball, routing cube and aperture have different boundaries. Local completion sacrifices exact global commutation with these stencils. Visible routing speed is at most one. This has no bearing on the nominal packet speed .35, the maximum discrete dependency range of the free update or time to distribute commands.

## Measurement

At t=60 the unchanged [R63 detectors](../../round63/localgate/report.md) compare mean-subtracted signal with the registered pilot in a radius-six aperture. The temporal channel uses normalized real correlation and the negative signed field–velocity pairing. The second receiver includes correlation with the pilot shifted by minus one in each internal direction. The reference does not carry either input. Scoring uses the desired $-ab(1,1,1)$ translation. A strong pass requires the temporal label, less than .1 relative ideal waveform discrepancy, centroid error at most 2.1 and the aperture containing more than half the present and a quarter of launch tag power on both arms. It also requires sampled energy budget residual under 1%. The speeds below are unwrapped tag centroid displacements along the prescribed direction divided by 60, using eight samples to unwrap the periodic moments. They are trajectory averages. A passing speed alone does not establish multiplication.

Measure the signal's doubled Hamiltonian including both gradient forms, velocity and onsite potential as in R63. At every switch or routing event, compare the same region before and after with center and R fixed. Assign half of each crossing bond's energy to each endpoint. Exterior work includes both boundary and more distant effects, including energy transported across the cube boundary by routing. The signed changes in core and exterior sum to the whole-system jump. The sum of their separate absolute changes bounds the whole-system gross intervention work and discloses regional cancellation. The regional sums are intervention diagnostics. They omit free flux and recentering between events. Sampled residual refers to total energy minus initial energy and cumulative signed work, normalized to launch energy.

## Observations

Axis R S | N | Temporal | Pilot | Transport | Strong | Worst error | Pilot speed | Signal speed | Regional % | Exterior route % | Exterior switch % | Residual %
---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:
X 36 12 | 7 | 7 | 7 | 7 | 7 | 0.05783 | 0.32731 | 0.32729–0.32741 | 4.266 | 0.4546 | 0.5103 | 0.2375
X 36 8 | 7 | 7 | 7 | 7 | 7 | 0.0583 | 0.32739 | 0.32743–0.32762 | 3.83 | 0.4736 | 0.05243 | 0.2403
X 36 0 | 7 | 0 | 0 | 7 | 0 | 2.036 | 0.33059 | 0.32146–0.32964 | 15.33 | 0.9953 | 0 | 0.3767
X 24 12 | 7 | 4 | 7 | 7 | 0 | 0.4087 | 0.32731 | 0.32587–0.32798 | 25.19 | 5.976 | 9.577 | 0.3938
D 36 12 | 5 | 5 | 5 | 5 | 5 | 0.0451 | 0.33506 | 0.33502–0.33512 | 4.023 | 0.3703 | 0.443 | 0.2071
D 36 8 | 5 | 5 | 5 | 5 | 5 | 0.04577 | 0.33512 | 0.33508–0.33519 | 3.633 | 0.3948 | 0.03363 | 0.2081

X means axial motion and D means body diagonal. R is the core half-width in cells and S the physical switch radius. The three work columns are maxima within each group as percentages of initial signal energy. “Regional” sums both core and exterior absolute changes for both intervention types. Exterior terms split route and switch. Residual is the largest sampled relative discrepancy after signed work is removed. Joint and strong trial flags and perturbation diagnostics are available in results.json (`results.json`) and margins.json (`margins.json`).

### Resource check

Every retained transverse residue at fixed $(v,w)$ represents $2R+1$ moving positions along the instructed axis. Every selected axial column contributes the entire perimeter $6A-2d$, of which $2R+1$ positions are inside the core. The squared distance of the farthest corner is $2A^2+w^2$. [counts.py](counts.py) uses these identities to predict the total and exterior moved-site counts and the maximum coordinate and squared radius at each observation. Each count represents 125 field and velocity pairs. A simultaneous one-edge permutation requires one send and receive per moving vertex with buffering. Control distribution, switching electronics and detector production are outside the wave energy accounting.

### Reproduction

Use Python 3 with the standard library in this directory.

```sh
python3 audit.py
python3 run.py
python3 counts.py
python3 margins.py
python3 tabulate.py
shasum -a 256 -c checksums.txt
```

The mode is $100R+S$. In samples.txt (`samples.txt`) the first 40 columns match R63. The next four are exterior movement count, maximum coordinate offset in cells, maximum squared Euclidean distance in cells and total movement count. The final six are exterior signed switching and routing work, exterior absolute switching and routing work, and core absolute switching and routing work. A complete GPU rerun using [gpu.py](gpu.py) requires the authorized SSH alias cloudml on GPU index 3 with over 84,000 MiB free and the CUDA SM90 toolchain. It uses [wave.cu](wave.cu) and local route data, replacing the aggregate archive on success. No replay of the full time-dependent field is implied by the CPU-only checks.

### Interpretation

* **All seven X cases pass with R=36 at either switch radius.** The largest shifted-tag error is 5.83%. The signal follows the reference near .327. This is slower than the nominal .35 even when arithmetic is read correctly. For X at S=12, the smallest nonzero absolute temporal sign channel is about .00251. A relative perturbation of roughly .25% of the measured non-neutral signal can reach a sign boundary in the weakest case. The additional shifted-pilot observation has a much larger margin.
* **Smaller support and untouched coupling have distinct failures.** All X cases at R=24 and S=12 retain transport, yet none meets waveform tolerance. The shifted-pilot decoder still gets seven of seven and the temporal decoder four of seven. At R=36 with S=0 transport passes throughout, while both receivers miss every label. These results are specific to this controller and finite box.
* **The one-edge construction uses much of the box.** For X operands $(1,−2)$ at R=36, 48,053,094 out of 86,601,912 moved visible sites counted across layers are outside the cube. The farthest corner reaches a torus Euclidean distance 21.87. The entire-box R63 circuit can be replaced by bounded local cycles for these cases, but the substantial exterior footprint and an independently commanded coupling switch remain essential caveats. The experiment provides no autonomous law selecting the controller.
