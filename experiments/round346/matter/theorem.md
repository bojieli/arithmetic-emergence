# How radiating a field can prevent complete dispersion from positive initial energy

Everything below concerns smooth enough radial solutions on the unbounded half-line of the R126 reduced partial differential equations at c=1. Assume global existence, validity of the continuity and characteristic identities, conservation of unit action and conservation of energy. No theorem about existence of those solutions or the underlying microscopic field is used implicitly. The broad-shell theorem does not require numerically measured field values. A separate, conditional test for the smaller simulated shells does.

## Keep the outgoing part when completing the energy square

Write u=rψ, v=rΦ, q=|u|² and β=N⁶∈[0,1]. Use radial integrals without 4π. The regular origin conditions are u(0)=v(0)=0. The equations are

    i u_t = −u_rr − v u/r,
    v_tt − v_rr = q/r − β v⁵/r⁴,       ∫q=1.

Define T=∫|u_r|², Q(r)=∫_r^∞ q(x)/x dx, and w=v_t−v_r. The exact energy can be written

    E = T + ∫[(v_t²+v_r²)/2 + βv⁶/(6r⁴) − vq/r]
      = T − ½∫Q² + ½∫[v_t²+(v_r−Q)²] + ∫βv⁶/(6r⁴).

The second line follows by substituting v(r)=∫₀ʳ v_r into the interaction. Since Q≥0, the positive square bracket with its factor ½ is at least [w]₊²/4 pointwise. Brackets with subscript + denote positive part. This term is valuable even when E is initially positive.

As in R126, ∫q/r≤√T follows by expanding ∫|u_r−u/r+αu|² and optimizing over real α. The integral ∫Q² is the pair integral of q(r)q(s)/max(r,s). For both radii below R bound by m_R √T where m_R=∫₀ᴿq. The complement contributes at most (1−m_R²)/R. Minimizing over √T now gives, for any region D at that time,

    E ≥ −m_R²/16 − (1−m_R²)/(2R) + ¼∫_D [w]₊².              (1)

If the last term is bounded below by B>E at all future times, then for any R>8 with 1/(2R)<B−E,

    m_R² ≥ [B−E−1/(2R)] / [1/16−1/(2R)].                   (2)

## An exterior estimate without an absorbing boundary

On a positive-radius outgoing ray r=t+s, w satisfies

    d w(t,t+s)/dt = q/(t+s) − β v⁵/(t+s)⁴.

The first term has a known sign. Control the second by a bootstrap on an entire outgoing cone. Start the cone at time t₀ and radius a>0 and write τ=t−t₀. Suppose the free one-dimensional wave formula from data at t₀ is bounded in absolute value there by b₀. A sufficient b₀ is sup_{r≥a}|v|+½∫_a^∞|v_t| from that slice. Pick b>b₀ and put

    U(τ)=b+½ log(1+τ/a),
    C_j(b)=∫₀^∞ (b+y/2)⁵ exp(−j y)dy
          =Σ_{i=0}^5 choose(5,i) b^(5−i) i! / (2^i j^(i+1)).

Inside r≥a+τ the backward characteristic triangle never meets the origin. Under |v|≤U, its Duhamel integral of q/r is bounded by ½∫₀^τ ds/(a+s), by unit action. The absolute nonlinear contribution is at most

    (1/6) ∫₀^∞ U(s)⁵/(a+s)³ ds = C₂(b)/(6a²).

If b₀+C₂(b)/(6a²)<b the bootstrap closes by continuity. One can apply the same argument on each compact backward triangle. Along each outgoing ray starting at r≥a the total possible future decrease of w is at most C₃(b)/a³. Therefore a positive-part integral of [w(t₀,r)−C₃(b)/a³]₊²/4 on any such initial interval gives a lower bound B at every later time on the translated interval of rays. This accounts for possible future reabsorption by the nonlinear term.

## A positive-energy example proved directly from its launch

Take W=2¹⁸ and two disjoint intervals [W,2W] and [2.1W,3.1W]. On each starting at d, set

    u(r,0)=√[4/(3W)] sin²(π(r−d)/W) exp[−i r²/(4W²)].

Set u to zero elsewhere and v=v_t=0. An arbitrary constant relative shell phase also works. Each shell has half the action. The kinetic energy is bounded by [4π²/3+3.1²/4]/W²<16/W² and all other initial terms vanish. This launch is positive in total energy. Its scalar binding field is entirely unprepared. The compact profiles have a continuous first derivative and piecewise bounded second derivative, sufficient if the indicated solution identities hold.

From ∫Q²≤√T it follows that E≥T−½√T, hence √T<.6 throughout. Choose a cutoff χ between 0 and 1 equal to 1 on the original support, supported on [W/2,4W], with slope bounded by 2/W. The probability continuity equation and Cauchy–Schwarz give

    |d∫χq/dt| ≤ 2 ||χ′||∞ √T ≤ 2.4/W.

For 0≤t≤W/4 the translated interval t+[W/4,4W] contains [W/2,4W]. Integrate the positive source q/r over these rays and this time interval. Its integral is at least ∫₀^(W/4) (1−2.4t/W) dt/(4W)=7/160. Apply the exterior estimate with t₀=0, a=W/4 and b=1. On the same rays the total nonlinear loss integrated from zero to infinity is at most (15W/4)C₃(1)/a³. Since w starts at zero, for **every** t≥W/4,

    ∫_{W/4}^{4W} w(t,t+s) ds ≥ 7/160 − (15W/4)C₃(1)/a³ > .0437.

Cauchy–Schwarz gives a permanent B>.0437²/(15W), exceeding the initial energy. Taking R=20000W in (2) guarantees m_R>0.00004. The scale and the fraction make this a weak but nontrivial exclusion of complete dispersion. The proof neither forces concentration inside the initially empty center nor selects a stationary shape. The specific constants are checked with rational arithmetic in bound.py.

## Conditional test for the simulations

For N≤1 and zero scalar launch, take t₀=640 and a=300. A useful bound b=2 follows if the continuum solution has sup |v|≤1.05 and ∫|v_t|≤1.25 over [300,2000] at that time. The unmeasured tail can be bounded independently. Start at zero with a=1360 and b=1. For r≥2000 at t=640, the Duhamel estimate up to that time gives sup |v|≤½ log(2000/1360)+C₂(1)/(6·1360²)<.2. In this outer cone through time 640 the same estimate is below .2, so |v|≤1. Integrate the two endpoint contributions in the time derivative of the wave formula over r≥2000. Both sample radii at source time s no smaller than 1360+s. Therefore the integrated absolute derivative is ≤ log(2000/1360)+640/(3·1360³)<.391. Combining measured and tail pieces gives b₀≤1.05+½(1.25+.391)=1.8705. The bootstrap condition holds with b=2. The maximum future loss per ray C₃(2)/300³ is below 10⁻⁶.

For a finite-time criterion evaluate B₀=¼∫_{300}^{980}[w(640,r)−10⁻⁶]₊² dr. If the two data bounds hold and B₀≥.003, (2) applies with B=.003 to each low-energy unit-action case having E≤.00161. It then yields m₅₀₀≥.079 for every t≥640. Measurements with several discretizations test the hypotheses numerically. There is no validated PDE error enclosure here. This conditional result is separate from the direct broad-shell proof.

A simpler conservative screen uses D=||v_r||₂. Because E≥T+D²/2−DT^(1/4)≥D²/2−3(D/4)^(4/3), energies below .027 guarantee D<1. Hence |v|≤√r, and the entire future loss on a ray starting at r is bounded by 2β/√r. This is the earlier diagnostic saved by shell.cpp. It is useful for N=.25,.5 and too loose at N=1.
