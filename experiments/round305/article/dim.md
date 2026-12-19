## 13. Can the dynamics select three dimensions?

Consider a disturbance applied at one point, equally to all counter labels. Keep the force constant for 0.8 units of time, then remove it. Subtract the spatial mean of the resulting displacement, square the rest, integrate over space and average over time after release. Call this quantity S.

Ask when S stays finite as we increase the physical volume and reduce the grid spacing. In D dimensions the number of waves in a narrow interval of wave number p grows as p^(D−1). At small p the displacement scales as 1/p. At large p abrupt switching gives a 1/p² envelope. Squaring and counting modes gives two tests.

    Long waves       ∫₀¹ p^(D−3) dp
    Short waves      ∫₁^∞ p^(D−5) dp

![](art/finite.svg)

In three dimensions, increasing volume and resolution together gave S = 5.202, 4.135, 3.941, 3.854 and 3.810. A separate continuum calculation predicted 3.772. Even here the corresponding squared gradient diverges.

**Does the model actually produce this source?** We removed the external force and launched a wave that varies across the counter. Its gradients generate a neutral force. In 45 interacting runs the integrated drive during the second half was between 95.5% and 102.6% of the first half. The source spread out and kept acting.

The mathematical condition singles out three dimensions for one externally chosen experiment. The microscopic dynamics have yet to explain why that experiment should determine the number of dimensions.

