# Direct subtraction confirms the pure-mode slope in a uniform system

At fixed time 100 and step .025 the exponent measured from A/64 and A/128 is close to N−2. This test evolves real site fields and computes the charge directly at every step. It uses GMP floating-point arithmetic with MPFR trigonometric initialization. The charge sample is proportional to the sum over sites i and offsets l of Xᵢ(t)[Xᵢ₊ₗ(t+dt)−Xᵢ₋ₗ(t+dt)] weighted by Σₖ k sin(2πkl/N). The normalization cancels in the fractional variation. No torque integral enters this computation.

| Sites | Direct, uniform | Torque, radial | Predicted |
|---|---:|---:|---:|
| 19 | 17.0011 | 17.0009 | 17 |
| 31 | 28.9989 | 29.0006 | 29 |
| 51 | 48.9986 | 49.0011 | 49 |
| 101 | 98.9937 | 98.9962 | 99 |

At N=101, direct subtraction gives fractional peaks 8.95182 × 10⁻²³¹ and 1.41857 × 10⁻²⁶⁰. Both agree at all 24 printed significant digits between 1152 and 1536 bits. The 19-site control at A/512, step .05 agrees with the earlier Decimal implementation within 10⁻²² relative. Arithmetic precision does not eliminate time discretization error.

The [radial measurements](../../round1267/scale/report.md) include spatial propagation and different weights. Only the slope is comparable. This check gives no independent validation of the radial peak magnitude or of arbitrary mixtures. Run sh run.sh and python3 verify.py with Homebrew GMP and MPFR installed. Results (`results.txt`) · [Source](direct.cpp).
