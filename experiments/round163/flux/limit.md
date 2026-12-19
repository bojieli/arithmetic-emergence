# Why the two spatial strengths separate

This calculation explains a trend in the measurements. It was added after the primary results and is separate from the forecasts.

Consider a single traveling wave, with lowest five-site transverse cell vector and angular index r. Let $m_r^2$ denote the expectation of the bare spatial operator at zero axial wave number, multiplied by $n^2$. A transverse translation by five leaves the cell unchanged. A translation by four acts like the reverse of a single step. The hidden counter phase also has period five. Thus both spatial operators give the same value $m_r^2$ for this mode at zero axial wave number.

Set $h=0.2/n$, $k=K/n^2$, $H=1+K-k$. With a phase increment qh on each W step, the two scaled expectations are

$$
\lambda_n(q)=m_r^2+4n^2[k\sin^2(qh/2)+H\sin^2(5qh/2)],
$$

$$
d_n(q)=m_r^2+4K[0.8\sin^2(qh/2)+0.2\sin^2(4qh/2)].
$$

At fixed physical q this yields

$$
\lambda_n(q)\longrightarrow m_r^2+(1+K)q^2,
\qquad d_n(q)\longrightarrow m_r^2.
$$

The free wave and the full spatial source both retain the axial gradient contribution. The one/four interaction loses this contribution in the limit. For the harmonic 2 carrier in this experiment, $m_2^2=0.288705$. At $q=0.71$ and $n=4$, the two expectations are 0.890216 and 0.289757. The squared temporal frequency is 0.890390.

A pure positive-frequency wave on this branch has free energy per intensity close to its squared frequency in the units used here. Matching that energy as q rises therefore reduces the required intensity. The full spatial strength largely compensates for the intensity decrease. The one/four strength does not. The measured impulse also depends on spatial spreading and the age of the ordinary field. An initial spatial quotient alone does not give that impulse.

The limit of the quotient for a single carrier is $m_r^2/[m_r^2+(1+K)q^2]$. A balanced pair of opposite spatial carriers has the same quotient, even though its net momentum is zero. Assigning the speed of the center to that pair would miss both constituents' nonzero wave numbers. The finite-width forecasts instead evaluate the complete angular packet's spatial differences. They do not require identifying a single center velocity with the state of its constituents.

The expressions can be checked with the supplied symbol.py. Run this in the experiment directory.

~~~python
from symbol import wave
for n in (2, 4, 8):
    for q in (0., .22, .47, .71):
        z = wave(5, 2, n, q)
        print(n, q, n*n*z['lam'], n*n*z['interaction'], z['omega']**2)
~~~
