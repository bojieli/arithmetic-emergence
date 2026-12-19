# Independent derivative audit

Vary the uniform stationary direction by a real offset c at the stroboscopic phase. At first order its within-period profile is $c\chi_j$. The free force on a Fourier mode changes the diagonal recurrence coefficient by $.08\gamma L_kT_k^2 c\chi_j$. Thus, differentiating the product of four matrices,

$$
\theta'=-\frac{\operatorname{tr} P'}{2\sin\theta}.
$$

On a single positive temporal branch with its real-field conjugate, the generator $G=4h^2 Q$ equals $\theta I$ where $I=-2\sin\theta |A|^2/b$ is the positive action and b is the upper right entry of P. The frozen correction for the term linear in c predicts $G'=-.32\gamma L_kT_k^2\beta_k |A|^2$ at fixed action. Equating the derivatives gives the independent identity

$$
\theta'=.16\gamma L_k T_k^2\beta_k b/\sin\theta.
$$

The calculation in sensitivity.py compares the trace derivative to this value for all 64 distinct input frequencies of the two ensembles. This is a first-order stationary-offset check. It cannot guarantee closure for a nonstationary interacting field.
