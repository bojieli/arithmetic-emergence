# Which part of the product survives mixed transport?

**Every mixture preserves a product already encoded as a central shift.** Even a graph with no twisted propagation would pass that test if an external operator prepared both arms. A separate experiment obtains the product from propagating waves alone for each sampled positive twist weight. It requires coherent probes and calibrated ports. The weakest useful signal drops quadratically as the ordinary channel takes over.

## Left and right translations

Work modulo $(10,10,5,3)$ in $(x,y,z,w)$. The short W cycle suffices because the wave test uses at most two ticks and only first arrivals in Y. The group multiplication on the first three coordinates is
$$
(x,y,z)(u,v,t)=(x+u,y+v,z+t+xv).
$$
Right X increments x, right Y increments y and adds x to z. Left X increments x and adds y to z, while left Y increments y alone. Let S increment z. The real wave equation is the round 38 recurrence
$$
u_{t+1}=1.72u_t-u_{t-1}+0.04 A_\eta u_t+0.004u_t\log u_t^2,
$$
with zero onsite product at zero. Adjacency $A_\eta$ gives unit weights to both X and W directions. For each Y direction it mixes right Y with weight $\eta$ and left Y with weight $1-\eta$, including their corresponding inverses. When the destinations coincide the weights add.

In **path order**, walking right X by a, right Y by b and then their inverses in that order adds $ab$ to z. Walking the analogous left path adds $-ab$. The implementation verifies both endpoint formulas on every vertex for every ordered pair in $[-2,2]^2$. Since S commutes with every term, applying the full right word to both time slices commutes with arbitrary subsequent propagation. This statement is independent of the packet's motion, localization, speed and waveform. It also holds with a different W spacing. At $\eta=0$ the right Y gate is no longer a transport channel. Applying that word by external permutation would insert information absent from the dynamics.

The individual moves have different symmetries. For a permutation T, compare the weighted rows after pushing neighbors by T with the rows at the moved sites. The maximum row sum of absolute differences is

|Move|Defect|
|---|---:|
|Right X|$4\eta$|
|Left X|$4(1-\eta)$|
|Right Y|4|
|Left Y|0|
|S|0|

For example right X moves a vertex to the next column without the compensating shift in z. Its two twisted Y destinations differ by one from the new column's destinations, each contributing twice their weight. Left X compensates the twisted shift and instead displaces both ordinary destinations. Right Y changes both X destinations. Direct row comparisons verify the identities. A motion protocol with evolution between successive path steps cannot in general replace the entire interleaved operation by the central word.

For $0<\eta<1$ no permutation lifting a one-site X translation of the base is a symmetry, even allowing arbitrary fiber relabeling. At $x=0$ each Y direction has one distinct endpoint and at $x=1$ each has two. This difference cannot be repaired by relabeling residues. Translation by five remains a symmetry.

**Changing coordinates is a separate control.** With twist $x-x_0$, shifting all sites and $x_0$ by one maps one description exactly to the other. Every weighted row and measured first arrival agreed under that relabeling in the numerical check. Moving only the experiment with $x_0$ fixed samples genuinely different columns.

## A protocol using actual wave propagation

No controlled path or residue permutation is applied to the evolving field. Launch a unit first harmonic $\cos(Bz)$ at $y=w=0$ on every x column, with $B=2\pi/5$ and zero old slice. This explicitly supplies a nonuniform tag. At $y=b,w=0$ take the first arriving sample at $d=|b|$ and measure the complex quadrature
$$
V_b(x)=\frac25\sum_{z=0}^4 u_d(x,b,z,0)e^{iBz}
  =0.04^d[1-\eta+\eta e^{iB\,\mathrm{sgn}(b)x}]^d .
$$
For $b=0$ the value is one. Only directed Y steps reach the detector this early. Neither the onsite nonlinearity nor other columns can contribute. The measured quadrature uses two phase-sensitive sums. A detector restricted to the residue mean would lose the entire first harmonic.

Set the two input ports at columns r and $r+a$. The direct decoder takes the phase of $V_b(r+a)\overline{V_b(r)}$ and chooses the closest of five roots of unity, abstaining on numerical ties. This works identically for pure twisted propagation. At $\eta=0.75$ the direct decoder gets all 25 labels correct at $r=0$ and only 21 at each of the other four origins. The naive phase ratio is sensitive to port placement.

### Five-column correction

For each port x take the ordered five quadratures at $x+s$ for $s=0,\ldots,4$. A discrete Fourier transform over s isolates the term in which every step used the twisted route:
$$
C_b(x)=\frac15\sum_{s=0}^4 V_b(x+s)e^{-iBbs}
       =(0.04\eta)^{|b|}e^{iBbx}.
$$
The binomial expansion has frequencies $0,\mathrm{sgn}(b),\ldots,b$. For $|b|\le2$ they are distinct residues with unique highest absolute order b for $\eta>0$. This allows a decoder given only the two ordered vectors. It takes the largest absolute order with magnitude above $10^{-12}$ in the reference, then takes the phase ratio of that bin at the two ports. The phase is $Bab$ modulo $2\pi$ for every r. A control using the prescribed b bin independently checks the coefficient formula.

This decoder receives neither operand numerically. The experimenter still sets a by the relative detector placement and b by signed observation row and sample time. The ordered aperture, launch and phase orientation are externally supplied. A shared rotation of the residue tags cancels from the ratio. The construction is a calibrated short-distance readout. It does not move a localized information-bearing packet through the aperture, and it does not recover an absolute residue origin.

For $0<\eta\le1$ the weakest selected bin over the tested inputs has magnitude $M=(0.04\eta)^2$. If each complex quadrature has error magnitude at most e, the normalized five-point transform has error at most e in each bin. With a detection threshold between e and $M-e$, no higher absent bin is selected. The phase error of the two-arm ratio is at most $2\arcsin(e/M)$, so $e<M\sin(\pi/10)$ suffices for the nearest-root decision given such a threshold. This is a deterministic sufficient tolerance with threshold adjusted to the error bound. The fixed numerical cutoff is for noiseless runs. The direct and corrected decoders consume different numbers of measured quadratures.

## Directional bandwidth in the first internal harmonic

To isolate linear transport, take the positive transverse Laplacian $4I-A_{\eta,XY}$, holding W momentum zero. The residue-uniform band is independent of $\eta$. In the first internal harmonic the five-column Bloch matrix has diagonal
$$
4-2(1-\eta)\cos q-2\eta\cos(q+Bx)
$$
and nearest off-diagonals −1, with corner phases $-e^{\pm iK}$. Here K is the phase per five X sites and q per Y site. We report the change of its lowest eigenvalue between K endpoints at $q=0$ and q endpoints at $K=0$. These are squared-frequency widths in a linear oscillator with a common additive onsite stiffness. They are not group velocities of the nonlinear packet.

To verify the extrema, first remove the scalar ordinary term $-2(1-\eta)\cos q$. The determinant of the remaining matrix minus $\lambda I$ has form
$$
P_\eta(\lambda)-2\cos K-2\eta^5\cos(5q).
$$
Only the two full cyclic permutations carry net K phase. Cyclic relabeling makes the q dependence periodic in $2\pi/5$, and the degree-five Fourier terms come from the product of all diagonal entries. Increasing the sum of cosines with their positive weights lowers the first root because the determinant is positive below the least eigenvalue and decreases by a constant at fixed $\lambda$. Thus both extrema occur at 0 and π along each stated cut, including the restored ordinary Y term. A fixed five-site X cell is used at every weight. At $\eta=0$ this folds the ordinary X band into five branches. The complete unwrapped ordinary bandwidth in either direction is 4. Comparing the folded X width with the full Y width at zero cannot establish physical anisotropy there.

|Twist weight|X width|Y width|Direct correct / 125|Five-column correct / 125|Weakest selected product bin|
|---:|---:|---:|---:|---:|---:|
|0|0.381966|4|45|45|absent|
|0.10|0.292036|3.600002|45|125|0.000016|
|0.25|0.192958|3.000128|53|125|0.000100|
|0.50|0.098718|2.002618|45|125|0.000400|
|0.75|0.053529|1.011949|109|125|0.000900|
|0.90|0.038167|0.422050|125|125|0.001296|
|1|0.030799|0.030799|125|125|0.001600|

At zero twist the automatic decoder finds only the constant bin and predicts zero for every input. With positive twist the filtered decoder scored 125/125 at all 20 sampled positive weights. These are five origin placements for each of 25 signed pairs from a common trajectory at each weight. They are deterministic checks rather than independent statistical trials. A wider sampled lowest band comes with a smaller guaranteed product signal in this family. The tradeoff is in robustness of this particular wave readout. Exact equivariance of an externally completed word imposes no such tradeoff.

Run Python 3 on run.py. It uses the standard library, full real recurrences on 1,500 sites, independent path actions, weighted row checks and a symmetric Jacobi eigensolver at the real Bloch endpoints. The largest complex residual of either first-arrival or filtered predictions was below $6.7\times10^{-17}$. In results.json direct and blind scores are grouped by origin, while filtered gives scores for the control selecting the supplied b bin. The zero-weight supplied-bin control abstains for nonzero b. The automatic control instead chooses the only available bin.
