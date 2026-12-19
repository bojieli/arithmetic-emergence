# What the two fourth-harmonic ratios identify

## A wider class of force laws

Write c for the free long-wave phase speed. On the diagonal ring assume a nonzero quadratic coupling symmetric in the two inputs, invariant under spatial inversion, with no constant term and with symbol

$$
K(ik,jk)=\gamma\alpha k^2 [a(i^2+j^2)+b i j]+O(k^4),
$$

where $\alpha=3(K_0/n^2+25H)$ is the coefficient of $k^2$ in the free spatial operator. The letters a and b here parameterize force coefficients. They are unrelated to input amplitudes A and B. The integers i and j index the input harmonics. For any of the models below the free phase and homogeneous profile are the same.

In the limit of [the R326 calculation](../../round326/routes/limit.md) the reduced vertex weights become

$$
w_{11}=\frac{2a+b}{4},\quad w_{12}=\frac{5a+2b}{3},
\quad w_{13}=\frac{10a+3b}{4},\quad w_{22}=\frac{2a+b}{2}.
$$

Integration over the ordered interactions gives the common ratio of the contributions through 1+3 to those through 2+2 for both the $A^2B$ and $A^4$ terms,

$$
\rho=\frac{w_{13}w_{12}}{2w_{22}w_{11}}=
\frac{(10a+3b)(5a+2b)}{3(2a+b)^2},
\qquad 2a+b\ne0.
$$

The argument assumes no cubic acceleration, and a direct fourth-degree acceleration of order $O(k^2)$ or smaller on the selected inputs. Otherwise terms at the same weight might contribute through other routes. This is an amplitude-coefficient statement with $Pk\to\infty$ and $Pk^3\to0$.

For a force obtained by varying a translation-invariant scalar potential, the cubic kernel of that potential is symmetric in all three momenta. On the conserving plane $k_1+k_2+k_3=0$, a symmetric quadratic form is proportional to $k_1^2+k_2^2+k_3^2$. Substituting $k_3=-k_1-k_2$ gives $a=b$. This assumes the usual site inner product and no field-dependent kinetic metric. If the quadratic form is nonzero and the constant term vanishes, $\rho=91/27$. Reversing the inference is invalid. For $a\ne0$ and $z=b/a$, equality to that ratio gives

$$
(z-1)(37z+86)=0.
$$

The second solution is an explicit ambiguity.

## Controlled alternatives

The baseline is the [R290 force](../../round290/late/methods.md). Use the same linear L, final spatial filter T, field $s=Tx$, sixth-power potential and driving coefficients throughout. The force inserted in the tick recurrence is $T[\gamma F(s)-s^5/n^4]$.

* The full potential force has $a=b=2$ for the quadratic term with the factor $\gamma\alpha$ extracted. Its leading bracket for the pair is $i^2+j^2+(i+j)^2$.
* The alternative potential uses in the interaction only the weighted difference operator $D=K(.8 L_1+.2L_4)$ with $L_j(k)=6(1-\cos jk)$. Its quadratic coefficient is proportional to $4K$ where the full potential has $K+25H$. One control increases the coupling by $(K+25H)/(4K)$ to match these leading scales. A separate control keeps the original .32. The large rescaling is intentional. The fixed and adjusted strengths are reported separately.
* For three other controls use $F(s)=.75\lambda L(s^2)-3(1-\lambda)M(s)$, where M is the full edge density from R290. This gives $a=1.5\lambda$ and $b=6-3\lambda$. The coefficient $2a+b$ stays fixed at 6. The kernel generally lacks permutation symmetry among all three external momenta. These forces need not arise from a potential in the baseline site inner product.

Taking $\lambda=1$ gives $\rho=3$. Taking $\lambda=0$ gives $\rho=2$. Taking $\lambda=-37/3$ gives $(a,b)=(-37/2,43)$, hence $b/a=-86/37$ and $\rho=91/27$ again. The mixed law matches $w_{11}$ and $w_{22}$ exactly and the product $w_{12}w_{13}$ as well. All three leading fourth-harmonic coefficients therefore coincide with those of the original law. At the third harmonic, however, the coefficient of AB contains $w_{12}$ directly. Its ratio to the original is

$$
\frac{-13/6}{14/3}=-\frac{13}{28}.
$$

This calculation corrects the written target after observing the data. The original −13/56 used 28/3 in the denominator. Substitution of a=b=2 in the displayed expression gives (5×2+2×2)/3=14/3. The independently frozen finite-grid calculation always used the full recurrence. Its complex forecasts remain unmodified. The original target fails. The fourth-harmonic ambiguity can be tested by measuring another output of the same initial field. The calculation does not classify all possible laws outside this family.

## Numerical procedure

Each mode is projected onto its positive temporal branch in the free basis. The [R326 procedure](../../round326/routes/methods.md) supplies the input phase cycle, forced recurrence and route interventions. At the third harmonic the phase coefficients 1 and 3 select AB and $A^3$ respectively. At the fourth harmonic phase orders 0, 2 and 4 select $B^2,A^2B,A^4$. Suppressing a generated mode means subtracting its nonlinear force component only. The recurrence forecasts use the actual finite-grid symbols, including the direct fourth-degree force in both potential models. The three quadratic alternatives have no such direct term.
