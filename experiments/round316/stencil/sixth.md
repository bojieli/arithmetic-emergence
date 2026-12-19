# Follow-up after quartic test

The mixed quartic correction cures the θ=.2/n test but leaves the predicted transition at .2/n². Keep all three original controls. Try a further positive stencil with per-direction multiplier

    Fᵢ = 1+a sᵢ − b Σⱼ≠ᵢ sⱼ + l tᵢ sᵢ − d Σⱼ≠ᵢ sⱼ² + e sⱼ sₖ,

where s=sin² y, j and k are the other two axes, and t=4sin²(y/2). Determine l,d,e from vanishing degree-six anisotropy of the complete four-tick law. Check the same ceiling and controls. Predict convergence at .2/n² and a shifted finite error at .2/n³. Use independent 60-digit gap calculations where the difference between frequencies approaches double-precision roundoff.
