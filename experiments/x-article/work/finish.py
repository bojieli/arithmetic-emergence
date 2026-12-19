from pathlib import Path
import re
s=Path('work/literal.txt').read_text()
def part(a,b,m):
    global s
    i=s.index(a); j=s.index(b,i);s=s[:i]+m.strip()+'\n\n'+s[j:]
part('We simulated Maxwell', 'We studied this', """Light can perform arithmetic under specific physical conditions. In our simulations, electromagnetic pulses revealed how space was connected, but overlapping two waves in vacuum did not add their encoded numbers. Whether computation gives rise to space and time remains open.

## What would count as computation?

If you measure the time it takes a pulse of light to return, you can calculate how far it travelled. Who performed the calculation?

To test whether a physical system adds, choose two inputs independently. Specify in advance how each number is represented and how to read the result. Then change the inputs and check whether the same device returns their sum.

We applied that distinction to light. First we asked which whole numbers we could infer from a returning pulse. Then we asked whether the field itself could operate on two such numbers.""")
s=s.replace('We studied this with a steady electromagnetic wave described in a recent preprint (https://zenodo.org/records/24616012). Everything we report about pulses is a numerical prediction from a simulation. None of it was observed in the sky.', "Our starting point was a steady wave described in [a preprint about electromagnetism and the Poincaré homology sphere](https://zenodo.org/records/24616012). We simulated Maxwell’s equations, the laws governing electric and magnetic fields, on four fixed geometries. We did not measure cosmic echoes.")
s=s.replace('The simulated spaces and the period T','When a wave repeats, has the light returned?').replace('We used three further spaces','We used three further spaces').replace('Projective space has 2','\n\nProjective space has 2')
s=s.replace('Each time is the distance from the source to its nearest copy divided by c.', 'On the three-sphere the pulse travels a full circle. In the other spaces it can return sooner by reaching another copy of the source.')
part('In the Poincaré space the copies fall','[TRACE]',"""The nine groups in the Poincaré space add up to **120 copies**, including the source itself. The largest group, 30 copies at T/2, was the hardest to measure. After multiplying the magnetic field by c to put both readings in the same units, its peak was about 49 times the electric peak.""")
s=s.replace('We added random errors with a standard deviation of one thousandth of the emitted signal. Fits to the electric record alone recovered all nine counts in 52 of 5,000 trials. Fits to both fields succeeded in all 5,000. The fit had an advantage, since it was given the pulse shape and a list of 31 candidate arrival times.', 'We modelled random errors with a standard deviation of 0.1% of the launch signal. Using only the electric field, we recovered all counts correctly in **52 of 5,000 trials**. Using both fields, we succeeded in **all 5,000**. Both calculations assumed a known pulse shape and 31 possible arrival times.')
s=s.replace('Checking a degree-two pattern count','Which patterns can exist in each space?')
part('Moving from the source', '[FIG 3]',"""For example, in projective space we identify (z, w) with (−z, −w). Each of z², zw and w² keeps its value when both signs change. All three are allowed.

The Poincaré space imposes many more conditions. To check them all at once, average each pattern over the 120 copies. The result agrees at every copy. An already compatible pattern stays unchanged.

There’s a way to count the independent patterns left by this averaging. For a copy at angle θ, we can choose coordinates in which z and w rotate by opposite angles, θ and −θ. So z², zw and w² rotate by 2θ, zero and −2θ.

The opposite rotations contribute 2cos(2θ) together. The unchanged term contributes 1. Their sum is the weight of that copy. Averaging these weights counts the independent patterns because the averaging operation acts as 1 on each independent direction it keeps and 0 on the rest.

We know θ from the measured echo time t. That gives the weight **1 + 2cos(2πt/T)**.""")
s=s.replace('No degree-two pattern exists there.', 'No nonzero degree-two pattern in this family exists there.')
s=s.replace('The allowed patterns in the Poincaré space begin','The nonconstant patterns in this family begin').replace("Klein's invariant theory (https://math.dartmouth.edu/~doyle/docs/icos/icos.pdf)","[Klein’s invariant theory](https://math.dartmouth.edu/~doyle/docs/icos/icos.pdf)").replace('We call this number its winding.', 'These turns measure how the electric field rotates in time at a point where it is nonzero.').replace('whose wave has winding 34.', 'whose wave must turn 34 times in 2T.').replace('contains windings 14 and 22 only','contains only the original frequencies, 14 and 22 turns in 2T').replace('no new winding appears','no new frequency appears').replace('Multiplying the complex amplitudes gives 36, because each wave carries the extra 2. Removing one rotation of 2 gives 34. We did both steps in software.', '\n\nMultiplying the complex amplitudes adds their phases, the angles describing their rotations. That gives 14 + 22 = 36 turns. Each input includes two turns from the steady wave, so we counted that rotation twice. Subtracting the phase of the steady wave once gives 36 − 2 = 34. **We did both steps in software.**')
part('Laboratory experiments achieve','## Multiplication',"""## What light can do in the laboratory

There is a related experiment with laser beams. Here the **winding number** counts how many full cycles the phase completes as you move once around the beam axis. This is a spatial measurement, distinct from counting turns over time.

In [nonlinear optical experiments](https://opg.optica.org/josab/abstract.cfm?uri=josab-32-3-407), a material mixes two beams to produce an output proportional to the product of their fields. Their winding numbers add. For example, inputs of 2 and 3 would give 5. The material provides an interaction absent from the vacuum simulation.""")
s=s.replace('Other optical elements multiply a winding number by a factor built into the device (https://www.nature.com/articles/s41377-019-0222-2).', '[Other optical elements multiply a winding number](https://www.nature.com/articles/s41377-019-0222-2) by a factor built into the device.').replace('For two free inputs of degree d, each wave has winding d + 2 and the product needs d² + 2.', 'Could one fixed device multiply two independently chosen integers? Return to the simulated wave family. Even when both inputs have the same degree d, each wave turns d + 2 times and the product needs d² + 2 turns.\n\nTake a device that only adds signals, multiplies up to three factors per step and uses fixed reference frequencies.').replace('A fixed finite sequence','\n\nA fixed finite sequence')
s=s.replace('This is a mathematical consequence of linearity and adds no evidence. Multiplying both fields by √0.85 also turns the 2E₀ wave into a valid solution with energy 1.7E₀. Discrete energies would need a further law.', 'The equations let the background and the pulse evolve independently. Subtract the background and the same pulse remains.\n\nWhat excludes an energy between those levels? Energy scales with the square of field strength. Multiply both fields of the 2E₀ wave by √0.85 and you get a valid solution at 1.7E₀. The classical equations used here allow that intermediate energy. The proposed discrete sequence needs another physical explanation.').replace('The energy comparison','Does geometry fix the energy of light?').replace('Our simulation shows less.', 'A simulation answers a different question.')
s=s.replace('The hypothesis that computation gives rise to space and time is untested here.', '**We assumed space, time and physical laws before we started computing.** That leaves the stronger hypothesis untested.')
s=s.replace('and no measurement and re-preparation between stages.', 'without measuring the answer and preparing a replacement.').replace('with freely chosen inputs without','with freely chosen inputs, without')
s=re.sub(' +\n','\n',s)
Path('article.md').write_text(s.strip()+'\n')
