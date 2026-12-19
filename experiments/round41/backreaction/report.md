# Equal energy, different effects on a visible wave

Two hidden disturbances occupy the same visible point. Each has one positive and one negative entry, with exactly the same amplitudes. Change only the separation of the two entries around the hidden cycle. One disturbance produces **twice the change** in a passing visible probe. This holds even in the energy-conserving version of the rule. The absolute effect becomes small as the disturbance weakens.

## Matched preparations

Use the 10 by 10 by 5 by 9 graph. X advances x, Y advances y and adds x to the residue z modulo five, W advances w. Include the inverse edges. A visible sensor reports the signed average over z at each $(x,y,w)$. Start with zero previous slice. At the visible origin put $+\epsilon$ at residue zero and $-\epsilon$ at residue one (case A) or two (case B). Simultaneously launch an equal probe amplitude $P>\epsilon$ on all residues at visible site $(1,1,2)$. Read $(1,1,0)$. Selecting these preparations requires access to the hidden entries even though the measurement uses only means.

All initial visible means coincide. Every initial onsite moment coincides at each visible point. The hidden energy in both cases is exactly
$$
E_h=25\epsilon^2+V(\epsilon),\qquad V(u)=0.05u^2(1-\log u^2),\quad V(0)=0.
$$
This uses the two-slice energy $E(x,z)=[25\|x-z\|^2+x^T(7I-A_G)z+\sum_i(V(x_i)+V(z_i))]/2$ with zero old slice. $A_G$ denotes adjacency. The disjoint probe adds $5[25P^2+V(P)]/2$ to both preparations. This is a diagnostic for the explicit rule and an exact invariant for the secant rule below.

## Why the factor is two

The source and probe are four steps apart. At tick two the target receives the probe by two negative W steps. The hidden signal arrives along XY and YX, which differ by one residue. If $s$ denotes the initial hidden vector, the two paths add $s_j+s_{j-1}$ at j. Case A gives one positive and one negative contribution after cancellation. Case B gives two of each. The remaining contributions vanish.

The original rule is
$$
u_{n+1}=1.72u_n-u_{n-1}+a A_Gu_n+0.008F(u_n),
\qquad a=0.04,\quad F(x)=x\log|x|,\quad F(0)=0 .
$$
The first arrival at each target residue is $a^2(P+s_j+s_{j-1})$. Means through tick two agree everywhere because all earlier nonlinearity sees at most one path from the hidden source per site or a uniform probe. At tick three only the target's onsite term contributes to the difference. Subtract the probe-only and hidden-only readings to define the mixed response. At tick three
$$
M_B=2M_A,\qquad
M_A=\frac{0.008a^2}{5}[F(P+\epsilon)+F(P-\epsilon)-2F(P)].
$$
Convexity makes this positive. At small amplitude $M_A\sim 2.56\times10^{-6}\epsilon^2/P$. The two preparations remain distinguishable mathematically for arbitrarily small positive $\epsilon<P$, though measurement precision limits practical detection.

## Checking exact conservation

Repeat with round 39's alternative update. Replace $0.008F(u_n)$ by $-a[V(u_{n+1})-V(u_{n-1})]/(u_{n+1}-u_{n-1})$ with the derivative at equal endpoints. The discrete chain rule preserves E. For zero previous value the scalar response $R(b)$ satisfies
$$
R[1+0.002(1-2\log|R|)]=b.
$$
Use the bounded branch near zero. The response is odd and strictly convex for positive inputs here because the left side is increasing and concave. Put $p=aR(aP)$ and $e=aR(a\epsilon)$. The mixed effect now appears at tick two. The same cancellation gives $M_A=[R(p+e)+R(p-e)-2R(p)]/5$ and again $M_B=2M_A$. Thus differing energy drift cannot account for the effect in this variant.

## Numerical checks and limits

Run `python3 run.py` using the standard library. The secant implementation is included from round 40. For $P=0.25$, $\epsilon=0.025$, the hidden energy is 0.0158868 and total initial energy 3.95161. The explicit mixed responses are $6.41\times10^{-9}$ and $1.28\times10^{-8}$. Their difference is 3.17 parts per million of the probe-only reading. The corresponding secant difference is 7.70 parts per million. Across the secant tests the largest absolute total-energy drift for the two preparations through tick four is below $5.4\times10^{-15}$.

All five cyclic relabelings and the reversed twist preserve the contrast. A commuting graph or a linear wave rule removes it. We swept three probe strengths and six relative disturbance sizes per nonlinear rule. At $\epsilon/P=0.0125$ and $P=0.25$, the explicit normalized contrast $(M_B-M_A)P/\epsilon^2$ is $2.56007\times10^{-6}$. Repeated runs gave identical JSON.

Total energy and initial visible means do not suffice to predict this local scattering experiment. A hidden correlation changes how paths add. This leaves open whether energy controls some distant or averaged observable. No gravitational force, universal coupling, or violation of gravitational equivalence follows from this test.
