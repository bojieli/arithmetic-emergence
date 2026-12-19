# Phase errors can obscure the arithmetic signal

Use the nine-launch detector of the blind study at time two, with N of 96 and ε of 0.1. Add independent zero-mean Gaussian errors to each of the two input phases in every launch. Recompute the nonlinear dynamics using those actual phases. Run all 36 unordered input pairs for twelve independent sets of errors, reusing random draws across noise levels. There is no additive detector noise in this experiment.

With ideal weights, angular standard deviation 0.005 yields 273 correct decisions in 432. At 0.02 the score is 18 and at 0.1 it is one. Strong input lines leak into the much weaker selected channel.

For a calibrated reconstruction find nine complex weights whose sum against $\exp[i(mφ+nψ)]$ is one for $(m,n)=(1,1)$ and zero for the eight remaining pairs in $\{-1,0,1\}^2$. Solve the nine equations by pivoted elimination. The weights depend only on measured settings. This does not resolve arbitrary higher orders or guarantee a well-conditioned system for larger errors.

With launch errors of 0.02, exact phase records restore 432 of 432. Additional independent Gaussian phase measurement error of 0.001 radians preserves that score, while 0.01 leaves 89 correct. The distinction between knowing a launch phase and assuming it is therefore experimentally consequential. Real phase metrology and correlated detector errors remain untested.
