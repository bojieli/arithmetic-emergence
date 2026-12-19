# How far must a gauge field reach to recover two lightlike waves?

**On the period-five arithmetic graph, eight-step horizontal loops leave one transverse mode too soft. Ten-step loops are the shortest local remedy in the positive circulation model tested here.** With calibrated couplings both polarizations approach unit speed at long wavelengths. The extension adds real edge variables, a gauge constraint and magnetic energy. The original real scalar rule supplies none of these.

## Why the ordinary square fails

The original graph has 4,500 vertices. X increments x, Y increments y and adds x to a hidden label z, and W increments w. The periods in x, y, z and w are 10, 10, 5 and 9. Lowercase letters denote inverse moves. The path XYxy shifts z by one. Treating it as a closed square would give a spurious response to a pure gradient. In the first nonzero z harmonic the error has magnitude $|e^{2πi/5}-1|=1.17557$.

Put a real potential on each positively oriented edge. Let G map vertex values to endpoint minus starting value. Let C sum signed potentials around each selected closed path, multiplied by the square root of that path's weight. Take every translation of each face. Telescoping gives $CG=0$ exactly. The magnetic variable is $B=CA$, so $A\mapsto A+Gφ$ preserves it.

The XW and YW squares close normally. For horizontal faces enumerate cyclically reduced words with zero net x and y displacement in the covering plane, identifying rotations of the word and reversed traversal. Exclude winding paths across the periodic box. A path returns to its initial residue precisely when its signed projected area is divisible by five. The CPU enumeration finds four eight-step types and eight ten-step types of nonzero area. The eight-step types all have zero area. The ten-step faces used here enclose five unit squares, forming a two-by-three rectangle with one corner missing. Other zero-area ten-step paths are omitted.

A horizontal loop shorter than ten has absolute signed area at most four. This follows by bounding area by the number of positive horizontal steps times the number of positive vertical steps. Thus it can close only with zero signed area. Its response to slowly varying horizontal magnetic flux loses the constant term. The circulation then starts at second order in momentum times the potential. Its squared energy starts at fourth order. Even mixed loops obey the same projected area restriction when testing an in-plane wave with horizontal polarization and no w dependence. A positive sum of these short circulations cannot restore the missing quadratic stiffness. This obstruction concerns fixed-range, nonwinding face energies with conventional edge inertia.

## What the extension assumes

Use unit edge inertia. In temporal gauge set $K=C^*C$ and evolve

$$A_{n+1}=2A_n-A_{n-1}-τ^2 K A_n,\qquad τ=0.2.$$

Impose the source-free constraint $G^*(A_n-A_{n-1})=0$ initially. It persists because $G^*C^*=0$. Adding a time-independent gradient has no effect. Only magnetic fields in the image of C are allowed. Treating all redundant face entries as independent would add unphysical stationary components in the kernel of $C^*$.

Each vertical square has weight one. Assign each eight-step type weight $β/3$ and each selected ten-step type $γ/200$. We test $β=0.4$, $γ=1$. The denominator 200 is eight faces times area squared. This calibration equates long-wavelength horizontal and vertical magnetic stiffness. The eight-step weight controls higher-order dispersion. The graph alone does not fix either weight.

The centered recurrence conserves

$$\frac12\left(\|(A_n-A_{n-1})/τ\|^2+\operatorname{Re}\langle A_{n-1}, K A_n\rangle\right).$$

A translated circulation of length s has operator norm at most s by the triangle inequality. Summing weight times squared length bounds the maximum stiffness by $32+4(2/15)64+8(1/200)100<71$, below the stability ceiling $4/τ^2=100$. The chosen step is stable for the stated weights.

## Two transverse branches

For a wave independent of z use edge-midpoint Fourier phases. Write $Q_i=2\sin(k_i/2)$, $h=Q_x^2+Q_y^2$ and $v=Q_w^2$. The gradient lies along Q. The first transverse vector lies in the plane containing Q and the w axis. The second is proportional to $(-Q_y,Q_x,0)$. For vertical propagation choose any orthogonal horizontal pair.

Define F as the average over all eight symmetries of the square of the following expression, with x and y now standing for momenta,

$$\frac{1}{25}|1+e^{ix}+e^{2ix}+e^{iy}+e^{i(x+y)}|^2.$$

The five terms are the fluxes of the five enclosed squares on the neutral quotient. The four eight-step faces compare two opposite unit fluxes separated horizontally, vertically or along either diagonal. Their squared Fourier factors sum to $3h-Q_x^2Q_y^2$. The two stiffness eigenvalues and temporal frequency are therefore

$$λ_1=h+v,\qquad λ_2=v+h\left[β(h-Q_x^2Q_y^2/3)+γ F\right],\qquad
ω=\frac{2}{τ}\arcsin(τ\sqrt{λ}/2).$$

With only the shortest faces, γ is zero. For propagation along x, the second branch then has $ω\sim\sqrt{β}k_x^2$. With γ of one both branches have $ω\sim |k|$. The averaged shape factor is $F=1-0.4h+O(|k|^4)$, obtained from the average coordinate variance of the five cells. Setting β to 0.4 also cancels the leading polarization splitting, giving $λ_2-λ_1=O(|k|^6)$. Common lattice dispersion remains.

At axial wavelength 160 the first phase speed was 0.99993832, the second was 0.02483328 with the shortest loops and 0.99993836 with the ten-step addition. Doubling the ten-step coupling pushed the second speed to 1.41391. Changing β to 0.5 left the limiting speed unchanged while increasing finite-wavelength splitting. The calibrated second branch had axial group speeds 0.999952 at momentum 0.02 and 0.672896 at momentum 2.5. Long-wavelength matching does not imply a universal speed at every wavelength or identify a causal front.

## Extra modes and checks

In a nonzero central harmonic the commutator Z = XYxy acts as a nontrivial phase. One may gauge away its open-path circulation because $Z-I$ is invertible there. Two of the eight-step faces are the reduced commutation relations of Z with X and Y. Once the Z circulation vanishes, these relations force $(Z-I)A_X=(Z-I)A_Y=0$ for a zero-curl field. The vertical squares then require the W component to be invariant under X and Y, hence also under Z. It vanishes too. Every zero-curl field in these sectors is thus pure gauge. This argument concerns fixed nonzero central character.

For each of the four nonzero characters, use X as a phased cyclic shift on five entries and Y as a diagonal phase $e^{i(k_y+2πrx/5)}$. W acts by $e^{ik_w}$. The ten possible y momenta group into two classes of five by shifting the x index. The x direction has two five-site cells. With nine w momenta this gives 144 representative blocks of multiplicity five. The code forms the incidence matrices directly from the oriented words. Each 15-component block has exactly five gauge zeros and ten positive eigenvalues. The smallest positive stiffness was 1.033552 with the calibrated extension. These additional gapped modes are present in the theory. The neutral sector has two propagating modes at each of 899 nonzero momenta and three global flat components at zero momentum. The entire graph has 8,998 positive modes, 4,499 gradient directions and three flat directions.

Direct diagonalization checked all 900 neutral momenta against both analytic spectra to within $1.8×10^{-14}$. The largest entry of CG was below $9×10^{-16}$ across all sectors. Three independent 300-step block evolutions using neutral and nonneutral initial data gave maximum absolute divergence below $5.1×10^{-14}$ and relative energy drift below $2×10^{-15}$.

This is a free, noncompact gauge extension with no matter coupling. The central period, local face set and stiffness calibration are explicit inputs. Enlarging the hidden period increases the minimal perimeter needed to enclose a nonzero multiple of its area. A fixed short face library cannot give the same remedy for arbitrarily large periods.

Run `python3 run.py` on CPU using only the Python standard library. Two runs reproduced `results.json` byte for byte.
