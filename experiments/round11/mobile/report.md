# Can a few excited sites carry most of their energy to another location?

We found no transfer of a majority of the total energy into a distant seven-site region during the four time units tested. Of 72 directed launches, the largest fraction in any such region was 16.73 percent. At the highest amplitude every launch kept at least 59.11 percent in the original seven sites at all sampled times. These bounds describe a finite search.

## Fixed dynamics and launches

Use the full six-neighbor graph with central period 12. X increments x. Y increments y and adds x to the central residue z. W increments w. Include their inverses. Keep the spacing and every coupling equal to one, and integrate

$$
i\dot\psi_i=\sum_{j\sim i}(\psi_i-\psi_j)+(|\psi_i|^2-1)\psi_i .
$$

Begin with unit background. At consecutive sites j on the chosen axis add $A c_j e^{ikj}$ to the field. Profile 0 uses weights 0.65, 1, 0.65 at −1, 0, 1. Profile 1 uses weights 1, 1 at 0, 1. The two profiles, two axes X and W, six amplitudes 0.5, 1.5, 2, 2.5, 3 and 4, and three phase increments π/4, π/2 and 3π/4 give 72 launches. The phase ramp applies to the disturbance. The phase and density of the total field therefore both vary. Initial energies differ between launches.

Use graph balls of radius 10, with exterior fixed at one. Sample every 1/32 from zero through four. Use fourth-order Runge–Kutta with 128 steps per unit at amplitudes through 2.5, and 256 at 3 and 4. Allocate each internal edge energy $|\psi_i-\psi_j|^2$ equally to its two endpoints. Allocate the full boundary edge energy to its interior endpoint, and add the local potential $(|\psi_i|^2-1)^2/2$.

## Test and results

A core is one vertex plus its six neighbors. Every launch starts with at least 83.60 percent of total energy in the origin core. Scan all complete cores whose centers lie at graph distances three through R−1, where R is the boundary radius. These are disjoint from the origin core. The starting distribution can have a small share outside that core. The criterion allows arbitrary redirection and does not require that a displaced core stay coherent for more than one sample. The forward statistic instead requires axial coordinate at least three. Fractions use the instantaneous total energy.

| Launch amplitude | Largest remote fraction | Largest forward fraction | Final fraction in original core, range |
|---|---|---|---|
| 0.5 | 16.73% | 7.37% | 3.11–4.71% |
| 1.5 | 16.15% | 7.21% | 3.11–4.55% |
| 2 | 15.45% | 6.97% | 2.82–4.40% |
| 2.5 | 13.50% | 8.32% | 1.75–4.23% |
| 3 | 10.46% | 6.43% | 2.29–84.33% |
| 4 | 6.22% | 3.05% | 64.26–90.18% |

The maximum remote fraction occurred at time 0.46875 for the two-site X launch of amplitude 0.5 and increment π/2, centered at (x,y,w,z) = (2,0,−1,0). The largest forward fraction was obtained by the two-site W launch of amplitude 2.5 with increment π/2. Eighteen launches ended with a majority in the original core. Motion of an energy centroid alone could also result from spreading.

## Checks and limits

For each axis and profile at amplitudes 0.5, 2.5 and 4, select the phase giving the largest remote fraction. Repeat those twelve cases at radius 14 and separately with half the time step. Largest changes in peak remote fraction were below 0.0000002 and 0.0000009 respectively. The final origin fraction changed by as much as 0.04681 and 0.00144 respectively, so late local returns are less reliable. Reverse the phase ramp in six selected symmetric launches. Forward and backward maxima interchange to saved precision. Across all 102 runs the largest sampled relative energy drift was below 0.0000192.

A majority transfer between sampling times, wider moving states, other preparations, longer evolution and infinite-volume behavior remain open. The tests use the same microscopic equation as the planar pulse experiment. They measure full energy in compact graph neighborhoods. The planar comparison measured gradient energy inside a moving slab.

Run python3 run.py with a C++17 compiler. The script records summary maxima over all 129 sample times and stores a shorter trajectory every quarter time unit. The selected indices refer to zero-based positions in the base list.
