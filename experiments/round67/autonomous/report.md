# An incoming pulse can trigger local replacement without a scheduled reset

A local controller recognized the first pulse of a new calculation and recovered **64 of 64 replacement answers** at two speeds. It received no clock time, position, answer or reset command. It did receive a precise prediction of the field in the absence of a new input. Subtracting that prediction exposed the externally supplied pulse. This experiment demonstrates input-triggered control under those conditions.

Only 40 of 56 spatially eligible readings also met the concentration and comparison tests. Without the additional controller the original dynamics recovered 22 of 64 replacement answers. The controller changes the microscopic update.

## How the detector works

Each spatial cell carries five counter values. The ordinary wave step supplies its next predicted field f. We save that forecast and then allow any external input to change the field to u. The difference d=u−f is called the innovation. Let P replace the five values at a cell by their average. The controller C fires if the mean squared value of d−Pd exceeds 10⁻⁹. On firing it updates the current slice to Pf+d and the previous slice to its own counter average. This removes the old counter variation at the affected cell while keeping the incoming pulse. The check runs every tick of the input experiment.

The first operand b arrives as a pattern varying across the counter. The second operand a follows two ticks later and is identical across those five values. That distinction lets C recognize the first pulse of an operation. It detects an input channel. It has no way to determine whether the input is meaningful. Its state costs one forecast slice, five additional scalar values per spatial cell.

## Tests and failures

The initial answer is a modulo five for a=1,2,3,4. We then attempt to replace it with −a or 2a. We sample +36, +42, +48 and +60 after the second operation's final input. The speed parameters are 0.35 and 0.27, with the second held out during the design of this repeated-write trigger. Each set of four observations reuses the input histories. A complete readout still combines five synchronized phase settings of a calculated source pattern on an independently tracked moving disk.

C recovered all four primary −a replacements at +42 at both speeds. With no replacement attempted, the original answer remained readable at every sampled time. The isolated new operation also succeeded throughout. An empty background with the same driving pulses gave eight correct replacement readings of 64. All no-input experiments stayed below the detector threshold and triggered no resets. The whole-volume projected signal met the spatial and phase criteria on 16/32 cases at 0.35 and 24/24 eligible at 0.27. At 0.27 the moving and stationary control detectors overlapped at +36. Those eight observations count only toward phase recovery.

Three controls at speed 0.35 explain why the trigger works.

- **A** tests total innovation without regard to the counter structure. It fired again in roughly 497,000 to 498,000 cells on each a pulse, deleting much of the first input before the calculation could finish. It recovered 6/32 replacements and passed the spatial and phase tests together on none.
- **B** uses the same total innovation as A but suppresses further triggering for three ticks after firing. It recovered 32/32. Its 442,170 archived complex disk pixels matched C exactly. This version needs a four-state local timer, two logical bits, and assumes the two pulses arrive close enough together.
- **D** recognizes the same events as C but discards the arriving pulse during the reset. Every one of its 32 replacement measurements fell below the amplitude threshold.

The event count for every simulated scan history matched an independent CPU enumeration of the input supports. The control replication agreed with R64 to within 6.22 × 10⁻¹⁵. See [counts](counts.md) and [experiment and replay](method.md).

## What remains external

Two histories that are identical up to the moment before a possible input cannot tell a causal controller which one will receive a command. The successful controller instead observes the field immediately after the external addition and preserves the observed difference through the reset. Under exact prediction it effectively has direct access to the added input. The input still supplies the time and location of the event. A completely unforced trajectory never activates this rule.

The threshold depends on the input strength. The calculated worst-case allowance for error in the counter-varying innovation is about 1.60 × 10⁻⁵ in local root-mean-square units. This is a trigger margin and does not imply that the final answer survives propagation noise. The [timing and sensitivity analysis](limits.md) gives the derivation.

The receiver still uses a separately supplied trajectory and multiple phase settings. The detector, memory and projection are additional physical or computational resources. The experiment does not establish spontaneous arithmetic in the unmodified closed wave or physical deletion of every old signal.
