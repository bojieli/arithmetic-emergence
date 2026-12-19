# A vortex ring carries energy in three spatial dimensions

A ring of initial radius five moved 12.816 lattice units along W during 20 time units. At all 41 samples its vortex line was a single closed loop with unit winding, and at least 66.28 percent of the energy was within three lattice units of the measured circle. Reversing circulation reversed the displacement. A different launch with the same local density and matched total energy but no winding gave no such loop. The test demonstrates finite-time three-dimensional transport of an extended excitation. It does not establish the existence of point particles, asymptotic stability or emergent relativistic kinematics.

## Exact sector and numerical rule

Use unit spacing, period 12 and the same complex field as round 10,
$$
i\dot\psi=-\Delta\psi+(|\psi|^2-1)\psi.
$$
For a field independent of the central residue, Y changes the effective coordinates only in y. The full graph equation reduces exactly to a Cartesian lattice in x,y,w. The field occupies every internal residue. Report energies per residue. We impose no rotational symmetry during evolution. The primary lattice has 48 sites on each axis with open ends (missing exterior bonds), centered at half-integer offsets from the origin. Classical fourth-order Runge–Kutta advances in increments 1/32. Sample every half time unit. Energy is the sum of squared field differences over undirected bonds plus half the sum of squared density departures from one. Split each bond contribution equally between its two endpoints.

## Preparation

Let $r=\sqrt{x^2+y^2}$, $D^2=(r-R)^2+(w-w_0)^2$. The initial modulus is $D/\sqrt{1.8+D^2}$. The profile width is a preparation choice. For phase, take half the oriented solid angle of a regular 64-sided polygon of radius R in the plane $w=w_0$. Triangulate around the center. For each triangle, let a,b,c be the vectors from the observation point to its corners, A,B,C their lengths. Add
$$
\operatorname{atan2}\left(a\cdot(b\times c),ABC+C(a\cdot b)+A(b\cdot c)+B(c\cdot a)\right)
$$
to the phase. This prepares circulation of one turn around the vortex line. Its sign reverses on conjugating the initial field. No velocity or driving term is imposed after launch.

Optional symmetry-breaking perturbations add the phase $\epsilon\sin(1.1x+0.7y-0.5(w-w_0))\exp(-D^2/8)$. This is a specified smooth deformation. The label phase_noise in the data describes its amplitude. It is deterministic.

## Tracking a moving loop

For each oriented elementary square count signed crossings of the negative real axis as the four complex field values are joined in order by line segments. With nonzero endpoints and no edge crossing zero this gives the winding integer, up to sign convention. Each pierced square defines an edge between neighboring cube centers. At each sample we count connected components and check that every involved cube has degree two and that the number of involved cubes equals the number of pierced squares. Also require unit signed flux through a half-plane at y = 0.5, x positive. These checks resolve a single closed discrete line at each recorded time. They cannot exclude events between samples.

Average the radii and axial locations of the pierced square centers to obtain a circle centered on the original axis. Measure energy within Euclidean distance three of this circle. For a smoother axial marker, average W inside the same tube with weights $\max(0,1-|\psi|^2)^2$. Use its change to quote displacement. With no pierced squares the stored tube and position fields are placeholders and have no tracking interpretation. For cross-control comparisons instead use a common target circle of radius five at W = 13 at the final time. A preliminary 44-cubed run informed this target. It is a diagnostic, not a blind prediction.

## Measurements

| Launch | Axial displacement | Final loop radius | Final fraction near fitted circle |
|---|---|---|---|
| Radius 4 | 15.235 | 3.199 | 73.18% |
| Radius 5 | 12.816 | 4.647 | 67.50% |
| Radius 6 | 11.120 | 5.524 | 63.49% |
| Radius 5, reversed | −12.816 | 4.647 | 67.50% |
| Radius 5, phase perturbation 0.15 | 12.805 | 4.596 | 66.70% |
| Radius 5, phase perturbation 0.4 | 12.784 | 4.572 | 62.77% |

The weighted position advanced at each measurement for the forward launches. The reference ring pierced 32 to 48 squares. Reflection across the original plane relates the opposite launches by symmetry. Perturbation tests cover two amplitudes with one shape. All these launches remain uniform around the internal cycle.

## Controls

Removing all phase variation gives identical initial density and smaller energy. For a stricter comparison remove the solid angle and use only a smooth phase perturbation, adjusting its amplitude by bisection from 1 to 1.15 to match the initial energy. At 1.125893132388592 the total energies were 403.80440833 and 403.80440948. Neither control showed any pierced square at any recorded time. At step 1/64 the winding launch placed 68.08 percent of its final energy in the common target tube, versus 0.259 percent for the energy-matched control. Other aspects of the currents and energy distribution were free to differ. This comparison establishes that the density and total energy alone do not fix the result.

Increasing the reference box to 64 cubed changed displacement from 12.816 to 12.836. Halving the time step changed it by under 0.0000002. Doubling the polygon resolution gave 12.813, and an axial registration shift of one quarter of a lattice site gave 12.843. These checks leave the physical lattice spacing at one. A continuum extrapolation would concern a different family of rules.

For the reference run the maximum sampled relative energy drift was below 0.00000021, and the relative drift of total density excess below 0.000000011. The energy-matched control excited shorter scales. Its energy drift fell from 0.000516 or less to 0.0000163 or less on halving the step and the target fraction changed by less than 0.000002. The control comparison above uses the finer step for both.

Run python3 run.py alongside ring.cpp with a C++17 compiler. All 13 trajectories reproduced byte-for-byte on rerun in the same environment.
