# Can the same mathematical rules explain arithmetic, matter, time and gravity?

## Research goal and main findings

**Our goal is to find a single mathematical model in which observers can discover arithmetic, build clocks from matter and measure a gravitational interaction.**

We studied this question in a classical field model. A field assigns a physical quantity to each location. In our model each location also has an internal structure. A small set of operations determines how the internal states connect and how disturbances move between them.

We asked two questions.

1. Can an observer infer the underlying arithmetic from physical measurements?
2. Once that arithmetic is known, which physical laws follow from it and which require more assumptions?

We tested different physical laws with the same arithmetic and different arithmetic systems with nearly identical physical behavior.

Five findings stand out.

- **Arithmetic can be inferred from wave measurements.** In two finite systems, an observer can identify the underlying group of transformations even after the spatial labels of the measurements have been removed.
- **Localized matter can form and persist.** In a prepared simulation, a concentration of oscillating energy retained about 78% of its early core energy after 100 million units of simulated time.
- **A common limiting speed can arise from unequal local speeds.** We established this analytically for one spatial arrangement. Changing correlations between neighboring regions can preserve differences in speed at large scales.
- **Physical clocks can approximate relativistic time remarkably closely.** Three clocks agreed with the predicted time shift to within 0.3% on one measure of accuracy. A more demanding test revealed a systematic dependence on their internal dynamics.
- **The smooth field equations admit a theory of scalar gravity.** They relate gravitational charge to energy under specific conditions. The theory predicts attraction and gives zero deflection of light in the exterior field.

These findings come from related versions of the model. Producing all five under the same assumptions remains an open problem.

## 1. How the model connects arithmetic and physical interactions

**The order of two elementary operations produces a measurable multiplication rule.**

Consider a system with three internal coordinates, x, y and z. Each takes one of five values, from zero through four. When a coordinate reaches five, it returns to zero. This is arithmetic modulo five.

Define two operations.

- **X** increases x by one.
- **Y** increases y by one and adds the current value of x to z.

Starting at (0, 0, 0), apply X followed by Y. The result is (1, 1, 1). Reverse the order and the result is (1, 1, 0). The first two coordinates agree. The third records the effect of changing the order.

Now apply X three times and Y twice. Each Y adds three to z, for a total of six. In arithmetic modulo five, the result is one. More generally, applying X *a* times and then Y *b* times adds the product a × b to z when we start at zero.

![Changing the order of X and Y changes the third coordinate.](figures/loop.png)

These operations generate the finite Heisenberg group. A group specifies how to combine and reverse operations. The three coordinates give 125 internal states. An independent fourth coordinate with five values increases that number to 625.

To turn this into a physical model, we assign a real field value to every state. Each operation connects one state to another. The energy associated with a connection increases with (u² − v²)², where u and v are the connected field values. As a result, the force on a field depends on its amplitude and on neighboring fields.

Small disturbances around a uniform background oscillate at characteristic frequencies. Larger disturbances can exchange energy between patterns of oscillation. The arithmetic constrains which combinations of patterns can interact.

For motion through space, we specify how neighboring locations interact and how the fields evolve in time. The experiments test which results depend on these additional assumptions.

## 2. How an observer can identify the arithmetic from waves

**The frequencies alone are insufficient. The spatial distribution of the response to a local disturbance contains enough information under specific symmetry assumptions.**

An observer disturbs one site and measures the response at every site. The observer knows the site count but has no coordinates or diagram of the connections.

We constructed a system with exactly the same frequencies in which all operations commute. That means changing their order never affects the result. Two systems can therefore differ in a basic property of their arithmetic while agreeing on every frequency.

### What nonlinear measurements reveal

Next we excited pairs of waves in the lowest positive frequency band. A band here contains the independent oscillation patterns that share a frequency. We measured how strongly pairs of these waves generated responses in other bands.

These interactions ruled out every commuting group in the model class we studied. A different alternative still reproduced all the measured strengths.

In this alternative, completing five X operations advances the third coordinate by one. The original system returns to its starting state after five X operations. The alternative requires twenty-five. Despite that difference, we could choose couplings that reproduce the complete spectrum and every measured interaction strength from two lowest-band inputs.

Changing one input to a higher band distinguished these two constructions. This gave us an explicit example of how the choice of experiment determines which features of the arithmetic become observable.

### Why the individual detector readings matter

Instead of adding together the response across detectors, we retained the signed response of each detector to a local disturbance. We isolated one frequency band at a time, normalized the readings relative to the source and sorted them by value.

The sorted list preserves how many times each response occurs. It discards all information about where those responses occurred.

We proved two identification results.

- **For 125 sites,** the sorted responses from the first positive frequency band determine the underlying group up to a renaming of its elements.
- **For 625 sites,** the first two positive bands suffice. The detector labels can be scrambled independently for each band. The observer never has to match a detector in one list to its counterpart in the other.

The proof assumes one real quantity per site, symmetric linear couplings and a particular form of spatial equivalence. For any ordered pair of sites, exactly one element of the unknown symmetry group must take the first site to the second. The proof also uses the number of independent oscillation patterns in each measured band.

These conditions leave many possible interactions. The conclusion identifies the abstract multiplication law. Several different physical systems can still have that same law.

### How much information can be missing?

The sorted responses have a useful property. Each operation and its inverse contribute the same value. Our groups have an odd number of elements, so the identity is the only operation that is its own inverse.

Set aside the source response. Every other distinct value must occur an even number of times. If one detector fails, the value with an odd count tells us which reading is missing.

Two detectors could fail in a way that removes both copies of a value. In that case we use two additional facts. The responses in a positive frequency band sum to zero. The sum of their squares is also known from the number of sites and the number of independent patterns in the band.

After restoring the odd counts, five missing readings can leave at most two unknown pairs. Their sum and their sum of squares determine both values. This gives **exact recovery with up to five arbitrary missing readings per band** when the retained values are exact and the source is known.

Finite precision requires a separate analysis. We designed a measurement using six local disturbances of controlled strengths and signs, resetting the system between trials. Each detector records 81 samples per trial. Under specified limits on gain variation, frequency uncertainty and total measurement error, the identification guarantee survives one missing nonsource detector at a precision equivalent to 23 bits over the chosen range.

We also ran a blinded simulation of a much sparser measurement. Here the task was to distinguish a short list of known candidate systems. We retained the source and thirteen randomly chosen readings per band. The source response was normalized to one.

With errors bounded by 0.00025, the procedure uniquely identified all 1,800 cases drawn from the candidate list and declined to classify all 800 unfamiliar cases. Increasing the error bound to 0.005 left 118 of 200 trials of the original 625-site system ambiguous. Deliberately choosing which readings to remove also made the task substantially harder.

The fourteen-reading result applies to those candidates and that sampling procedure. The mathematical identification proof covers a much broader class and requires more complete measurements.

## 3. How localized matter forms and how long it lasts

**The original interaction can concentrate initially distributed energy into a persistent oscillating object. Its lifetime depends strongly on its internal motion.**

We began with a smooth concentration of field amplitude and gave it an internal rotation. The different components oscillated in a coordinated sequence. We then evolved the field without prescribing the final shape of the object.

Some energy propagated outwards. Under favorable initial conditions, much of the remaining energy concentrated into a small region that continued to oscillate.

To measure persistence, we followed the energy inside a fixed radius. We compared preparations with the same total launch energy and different internal motions.

After ten million units of simulated time, we measured the following fractions of early core energy remaining in the region.

- **99.3%** for a selected rotating preparation.
- **83.4%** for a uniform internal orientation.
- **73.0%** for a randomly chosen rotating direction.
- **52.0%** for a random preparation starting at rest.

The reference energy matters. The best preparation had already emitted some energy while forming. It retained about 80.3% of its total launch energy at ten million time units.

We extended the selected trajectory to one hundred million time units. The energy inside the measurement radius had fallen to about 78% of its early value. A shorter experiment would have substantially underestimated the long-term loss.

These were spherical simulations with an absorbing exterior. They establish persistence under the tested conditions. They leave open how the object responds to distortions that break spherical symmetry and whether its energy continues to decline indefinitely.

### How finite arithmetic affects stability

The five-position coordinate supports oscillation patterns labeled by the number of full phase cycles around the coordinate. Interactions among four patterns conserve the sum of their signed labels modulo five. A total of zero, five or minus five is allowed.

We compared this original rule with a revised interaction that removes the terms totaling five or minus five. The revised rule has a continuous rotation symmetry and an exactly conserved quantity associated with that symmetry. Such a conserved quantity is called a charge. It helps protect a family of rotating solutions.

The two rules agree on small oscillations around the uniform background. They differ precisely in the interactions that distinguish conservation modulo five from ordinary integer conservation. A stability result for the revised rule cannot be transferred directly to the original one.

### Energy concentration and entropy

In a separate experiment we measured both the spatial concentration of energy and the distribution of kinetic energy among the internal patterns. We calculated how many microscopic arrangements of momenta were compatible with each observed distribution at fixed energy.

Energy became more concentrated in space while the measured distribution of momenta became compatible with more microscopic arrangements. Local structure and increasing entropy by this measure could coexist.

Reversing the initial velocities produced the same tendency. The initial conditions were specially prepared, and the measure described a particular way of grouping microscopic states. The experiment explains how concentration can accompany increasing entropy under those conditions. The origin of a preferred direction of time remains open.

## 4. How a common limiting speed can emerge

**Different microscopic propagation speeds can produce a single limiting speed at large scales. The result depends on the spatial arrangement of the interactions.**

In the simplest version of the field equations, every component has the same spatial coupling. A shared wave speed follows directly from that choice. To study whether a common speed could emerge, we allowed the strength of connections to vary with position and with the internal component.

We asked whether broad waves of different kinds travel equally fast in every direction and whether shorter waves could carry a signal faster. The second question requires a bound across all wavelengths.

### A construction with a sharp speed limit

We used the arithmetic group to generate a sequence of spatial connections. A deterministic procedure counts how many times it has visited each internal state. At each visit, the number of ones in the binary representation of that count determines which of the two operations, X or Y, to apply next.

The resulting sequence specifies the strength of successive connections in space. Each internal component experiences a different sequence of strengths. The construction starts every count at zero and copies a sequence across parallel lines in each spatial direction.

For this arrangement, we established a limiting speed of **0.71277 in simulation units**. The argument has two parts. An energy estimate bounds the signal that can propagate beyond this speed as the spatial grid becomes finer. Independently, broad pulses approach that speed. Together the results establish that the bound is attainable.

The claim applies to the specified initialization and range of field amplitudes. It concerns the limit of increasingly fine grids. At finite spacing the equations can produce very small responses beyond the limiting propagation distance.

### Why spatial correlations matter

A separate two-dimensional experiment tested whether local statistics alone could explain shared speeds. We generated the sequences along different lines independently. At long wavelengths, the measured speeds approached approximately 0.8474 in every direction tested.

We then changed how the lines were correlated while keeping the same statistical rule along each individual line. In one arrangement a directional speed difference of 4.70% persisted as the grid became finer.

![Long-wavelength speeds under independent and correlated spatial arrangements.](figures/speed.png)

The two speeds belong to different constructions. The planar result concerns long wavelengths. It shows why measuring each line separately can overlook the cause of a preferred direction. We supplied the spatial arrangement in both experiments.

### Can local rules generate the spatial arrangement?

We tested a separate preparation rule on a two-dimensional grid. Each location started with two independently sampled binary values. The probability of a one varied across the grid. At each update, each value became one if it differed from its neighbor and zero otherwise. This operation is called exclusive OR. It required no further random inputs.

After a specified number of updates, we used the resulting patterns to select the connections and held them fixed during the wave experiment. Across four trials on a 64 × 64 grid, the mean long-wavelength speed was 0.84734. Generating the steps independently with equal probabilities gave 0.84731. When initial values were shared along diagonals, a directional difference of 28.19% remained.

This gives us a local procedure for preparing a medium with nearly equal speeds. It still requires independent initial fluctuations, coordinated updates, a rule for assigning connections and a separate preparation stage. The original field equations have yet to produce this behavior on their own.

## 5. How observers determine time and how well physical clocks agree

**Local observations can establish event order. Measuring duration requires a calibrated process, and even calibrated clocks can disagree.**

### Inferring event order without timestamps

We gave an observer three local snapshots of the field in random order. Each contained simultaneous measurements of a small region and its neighbors. The observer knew the possible forms of the local forces. We withheld the intervals between snapshots and the strength of one part of the force.

For each possible middle snapshot, the observer tested whether the inferred change in motion agreed with the local forces. In all 480 clean trials with closely spaced observations, the procedure identified the correct middle frame.

With wider intervals the result depended on the motion. In one group of rapidly changing fields, the observer recovered the correct unique middle in only 54 of 240 trials. Reversing the sequence also leaves the middle frame unchanged. The experiment recovers local order up to reversal under favorable conditions.

We separately tested a clock that receives measurements in sequence without their timestamps. It counts changes in oscillation phase and compares them with an undisturbed reference of the same type. Across 15 recorded histories, the clock reproduced its densely sampled readings to within 3.02 millionths of a simulation time unit in root mean square error under the primary irregular sampling schedules.

Some deliberately uneven schedules failed. The reconstruction requires a reference and sufficiently frequent observations. The underlying equations still use a time parameter.

### Testing relativistic time with moving clocks

Relativity assigns an elapsed time to a path through spacetime. This is called proper time. If different ideal clocks travel along the same path, they should agree on that duration after calibration, regardless of their internal construction.

We tested three localized oscillating profiles, labeled weak, mixed and pure. The mixed and pure profiles share the same nominal frequency but distribute their internal motion differently. We first evolved each profile undisturbed to measure its reference rhythm.

We then sent waves through a matching profile to accelerate it away from its starting position, reverse its motion and bring it close to the starting position again. We tracked the moving object, measured its internal phase and compared its recorded age with the time predicted from its motion and the applied field.

One difficulty was deciding where to take the measurement. An extended object changes shape. Its estimated center can oscillate slightly, and the phase varies across the object. Even a small change in sampling position can affect the apparent rate of the clock.

We repeated the evolution while sampling at several nearby positions. One position estimate used only the current and preceding observations. We kept the same previously chosen correction for changes in oscillation amplitude across all three profiles.

In the uniform medium, the root mean square timing errors over the trip fell substantially.

- **Weak clock (W)** — from 1.101% to 0.172%.
- **Mixed clock (M)** — from 1.214% to 0.283%.
- **Pure clock (P)** — from 1.212% to 0.200%.

These percentages are relative to the peak predicted change in elapsed time. That change is a small fraction of the total time recorded by the clock.

![Timing errors for the three clock profiles before and after changing the sampling position.](figures/clock.png)

The spatially varying arithmetic medium gave a different result. Repeating the experiment at a second starting location changed some clock readings by several parts per million. On the finer grid, the weak clock passed both location comparisons at our two-parts-per-million tolerance. The mixed and pure clocks missed it. Further changes to the center estimate left substantial differences.

### Why agreement over a complete trip can conceal an error

The applied waves in the uniform experiment were symmetric around the midpoint of the trip. That symmetry allowed us to derive a separate upper bound on the time an ideal point clock could gain during each half of the experiment.

The bound allows every path consistent with the limiting speed and the endpoint conditions in the prescribed wave. It therefore gives us a way to test a clock even when we are uncertain about its precise trajectory.

The mixed clock accumulated less than the maximum permitted time in the first half. In the second half, its average reading exceeded the permitted gain by approximately **66 millionths of a simulation time unit** after the improved position estimate.

The two discrepancies partly offset each other when we evaluated the complete journey. Combining the readings at two different endpoints also allowed us to eliminate the adjustable coefficient in our amplitude correction. The excess remained.

The result excludes exact agreement for that family of clock readings in the prescribed incident field. A real extended object also changes shape and scatters waves. The calculation leaves open what happens when we include its own contribution to the surrounding field or measure a different internal process.

### Predicting the disagreement before the experiment

We used a separate calculation of the internal response of an extended object to predict what would happen as we varied how rapidly the incoming waves changed. We recorded the predictions before examining the new simulation results.

For each of the twelve planned comparisons, we averaged the second-half discrepancy over 81 late readings. The root mean square error of the predictions was **1.25 millionths of a simulation time unit** for those averages and **2.97 millionths** for the individual readings. Using the previous result for each clock without accounting for the change in the applied wave gave an error of 40.98 millionths for the averages.

For the weak clock, the calculation predicted that increasing the duration of each change in the applied wave from 80 to 100 time units would bring the complete-trip error below 1%. The measured error fell from 1.28% to 0.565%.

Our next experiment doubles the duration of every stage. We will test whether the clocks agree more closely as the external conditions change more slowly relative to the internal oscillations.

## 6. How scalar gravity arises and why three dimensions matter

**The smooth field equations can describe an attractive gravitational interaction. The same derivation explains both the relation between gravitational charge and energy and the absence of light bending.**

At each spatial location, the field has many internal components. We can describe them by an overall magnitude and a set of relative amplitudes. Let ρ denote the magnitude, normalized so that it equals one in the undisturbed background.

In the smooth limit, the equations for the relative amplitudes can be written using a spacetime geometry in which local measures of length and time are multiplied by ρ. In the notation of relativity, the metric is g = ρ²η, where η describes flat spacetime.

The field determines how this scale varies from place to place. In a weak, slowly changing exterior field, a small object experiences an attractive acceleration that decreases with the square of its distance from a localized source.

A separate two-body simulation measured how the acceleration changed over seven separations. The fitted exponent was 2.016, close to the inverse-square prediction of 2. The limited distance range and the assumptions of that simulation restrict how broadly we can interpret the agreement.

### Why the strength of gravity is related to energy

For a localized object that repeats its internal motion and has the required static exterior, we derived a relation between the strength of its distant scalar field and its total rest energy.

The calculation includes the energy of the field outside the measurement region. The remaining difference between gravitational charge and energy is a quantity whose average rate of change vanishes over a complete period.

Under those conditions, **the average gravitational charge equals the total rest energy** in the chosen units. Binding energy contributes to the result.

This identity concerns the field an object produces. How the object responds to an external field is another question. Two prepared cores responded to a weak applied impulse within 0.1% of the ideal prediction. Two objects that were still forming differed by about 3%. Their internal state mattered to the measurement.

The resulting theory is a form of scalar gravity related to Nordström’s theory. [Earlier research on emergent scalar gravity](https://arxiv.org/abs/0806.4239) has also shown how a field magnitude can define an effective spacetime geometry.

A decisive limitation follows from the specific geometry. Multiplying all local lengths and times by the same factor preserves the paths of light rays. In our model the corresponding neutral wave travels through the aligned exterior field without deflection. A viable theory of observed gravity must account for gravitational light bending.

### Why the fourth-degree interaction is compatible with three spatial dimensions

The interaction energy contains four powers of the field. In three dimensions of space and one of time, a common rescaling of lengths and times changes a spacetime volume by the fourth power of the scale factor.

These powers agree. If we require the equations to obey a particular symmetry under changes of spacetime scale and shape, the degree of the interaction constrains the number of dimensions.

The fourth-degree interaction selects three spatial dimensions under this requirement. We also constructed a sixth-degree interaction on the same arithmetic graph that satisfies the analogous requirement in two spatial dimensions.

This establishes a relationship between the interaction law, the symmetry and the dimension. Explaining why exactly three directions become physically extended would require a mechanism that chooses among possible dimensions during the evolution of the system.

## 7. What the results establish and what remains open

**The arithmetic is easier to infer from physical measurements than the full physical laws are to derive from arithmetic.**

The arithmetic constrains the allowed interactions. The arrangement of spatial connections affects propagation. The internal state of an object affects its clock. The common kinetic law and the degree of the interaction determine whether the scalar description of gravity applies.

Our next tests address three questions.

1. **Can different material clocks approach the same proper time?** We will compare the measured discrepancies with predictions made before changing the duration and strength of the applied waves.
2. **Can the medium evolve while signals propagate?** The local preparation experiment holds the connections fixed during measurement. We want to test whether a common speed persists when the connections evolve with the waves.
3. **Can a more general gravitational interaction preserve the successful predictions?** A candidate needs to account for both the motion of different kinds of matter and the bending of light.

The clearest test of the original goal is whether we can keep the finite arithmetic unchanged while deriving these physical properties with fewer independent assumptions.
