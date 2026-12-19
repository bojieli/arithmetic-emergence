# Can a moving wave carry a sign, a phase and a clock at once?

**Summary.** The frozen receiver read the binary sign throughout every trial, yet only one of 18 radius-eight settings passed the fine phase test and none maintained the predicted constant rate across all short windows.

![Which phase and clock tests passed on the moving carrier](clock.png)

## What was predicted before testing

The field is a real number at every point of a periodic three-dimensional grid, with five copies per point. A step in Y cyclically shifts the copy index by the X index modulo five. At every tick the local acceleration is the weighted sum of neighboring differences plus $(-1+0.1\log u^2)u$, with a numerical floor inside the logarithm. Along each axis the immediate neighbors carry weight 0.25 and the fifth neighbors weight 1. The mesh and time step are both 0.2. We used $500\times150\times500\times5$ real field values per time slice.

A localized oscillating packet has the same value on all copies. A small second Fourier harmonic across copies adds a separate complex phase. The writer takes that harmonic from an independently launched moving wave, rotates it by one of eight angles and copies half its value onto the neutral packet inside radius eight on two consecutive slices. Both states then evolve freely. At radius six we test only opposite signs.

The receiver knows the launch time, phase, graph and moving center. It estimates speed from the neutral center history over 30 time units ending at the write. It predicts a reference phase using a scalar perturbation equation driven by an earlier stationary neutral history and a lattice correction computed for this harmonic. It has no access to the moving pilot phase, written symbol or stationary second-harmonic measurement. The packet was **prepared using a boost formula**. This tests the persistence of prepared states and a particular prediction rule. It cannot establish that boosts emerge from arbitrary starting states.

We froze forecasts (`freeze.sha256`) before running the new written states. The [protocol](protocol.md) followed exploratory work on a separate set of trajectories. Three launch speeds, three directions and two write times give 18 conditions. They share initial data and model assumptions. The 180 trajectories and thousands of ticks are correlated deterministic checks. See [methods](methods.md) for the reference and thresholds.

## How much phase information survives?

At both radii the receiver identified the two opposite signs correctly at every sampled tick from writing through +120 in all 18 conditions. Every unwritten neutral trace stayed below 3 × 10⁻¹⁶, well inside the rejection region. The measured prewrite speeds ranged from 0.241 to 0.445.

The radius-eight results depend on the precision required.

* **Eight possible phases.** Sampling at +96, +108 and +120 gave perfect recovery in 18/18 settings. Testing all 121 late ticks gave 11/18 settings, 88/144 whole traces and 16,760/17,424 individual decisions. Over the complete 601 ticks only 6/18 settings passed. Every late decision met the magnitude thresholds. All mistakes were angular.
* **Timing and direction.** Late success was 7/9 for the earlier write and 4/9 for the later one. It was 5/6 along W, 3/6 along X and 3/6 on the diagonal. At nominal speed 0.47 the later X write missed 336 of 968 decisions.
* **Fine phase.** Only the W packet launched at 0.38 and written at 38 passed the stricter late test. Across the 144 traces mean angular RMS was 0.160 rad and the largest instantaneous error was 0.952 rad. Opposite signs tolerate nearly 1.57 rad. Eight classes tolerate only 0.393 rad.

Using an unscaled stationary reference gave 0/18 complete late eight-phase successes, a simple kinematic correction 6/18 and the older first-harmonic overlap 11/18. The latter also decoded every binary test. These data do not distinguish a unique overlap coefficient. A receiver supplied with the actual moving pilot attained 18/18 for all phase classes throughout and 18/18 for late fine phase. Radius six was tested only on two signs. There the projected reference passed zero fine phase conditions and even the pilot passed only two.

A supplementary robustness calculation holds the reference fixed. The distance to a wrong sign or rejection is the smaller of the correct signed projection and the measured magnitude minus 0.0002. Thus arbitrary complex readout errors smaller than 0.000638 at radius six or 0.000931 at radius eight preserve every late binary decision. This statement concerns additive observation error alone. Noise during evolution, or error in the reference itself, can have different effects.

## A clock needs more than a mean rate

The same prewrite speed predicted both the carrier and tag mean rates within the prescribed tolerance in 12/18 radius-eight conditions, or 96/144 trajectories. The kinematic approximation passed 40/144. At radius six the corresponding counts were 26/36 and 4/36. All trajectories passed the amplitude and sampled phase-step checks. End-to-end tag drift was below 0.080 turns.

For radius eight the mean-rate test passed all six slowest settings, five intermediate settings and just one fastest setting. The signed phases can be decoded even with a failed mean rate. Conversely, the later X write at 0.25 passed both mean rates and still failed 32 decisions.

In an [exploratory test](drift.md) we fitted every sliding window of 20 time units. Each radius-eight trajectory had at least one window differing from its predicted constant rate by 1.22% or more for the tag and 0.224% or more for the carrier. Even with the varying scalar phase forecast aligned at writing, every trajectory departed by at least 0.243 rad somewhere. The largest corresponding departure with the moving pilot was 0.183 rad. This failure of a constant-rate criterion can reflect ordinary waveform distortion and finite-window fitting. By itself it cannot distinguish an incorrect boost law from a nonlinear clock with a varying instantaneous rate.

## Where the phase errors originate

We removed the known input angles from all eight outputs and measured how far their phases spread around their circular average at each late tick. The largest departure was 0.001074 rad. The common angle relative to the forecast had RMS from 0.0595 to 0.3855 rad across conditions. The observed error is almost entirely shared by the symbols. The [diagnostic](common.md) uses known labels and cannot decode an unknown input independently.

An exploratory [receiver using the moving neutral carrier](carrier.md) as a timestamp attained 12/18 late eight-class and 3/18 fine successes. Adding a differential rate correction gave 9/18 and 1/18. Both local scalar integration variants gave 1/18 and 0/18. Access to the neutral phase supplied limited additional information.

The [arithmetic constraint](selection.md) comes from the internal translation. Let $D(\theta)$ be the measured complex coefficient after a rotation of the write by $\theta$. Shifting the five copies by one commutes with the update and changes the phase by $4\pi/5$. Therefore $e^{-i\theta}D(\theta)$ is periodic under $2\pi/5$. Its continuous Fourier orders can only be multiples of five. In eight observations the first possible nonconstant orders $\pm5$ map to bins 5 and 3. Higher orders can land there too. Because 5 and 8 are coprime, every sampled bin is allowed.

Exploratory Fourier analysis of the complex outputs after removing each input angle found that those two bins captured 90.2% to 98.4% of the nonconstant power. That power was very small. Its square root relative to total power was 0.000080 to 0.000284. These measurements are compatible with a weak angular correction to an almost linear response. The modular selection rule alone cannot predict its amplitude.

## Limits

These are finite-time, finite-box simulations with an external writer, a clocked update and a known moving center. The test does not measure spontaneous writing, long-term stability, clock universality or a physical origin of the arithmetic. The graph explicitly supplies the cyclic symmetry. A stronger test would predict the entire phase history under new speeds and write events, then compare the local rates and costs of spatial and scalar predictors.

[Reproduce all calculations](replay.md)
