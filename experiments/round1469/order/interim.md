# The order of calibration matters

Sections 5 and 7. At h=1, dt=.125 on seed 3301, predicting raw ages and then calibrating reduces the maximum low-noise quartic error over the late histories from .006557 to 1.193×10⁻⁷. Endpoint error falls from .003214 to 3.494×10⁻⁸. All eight individual terminal coordinates cross a calibration interval boundary in the calculation, contrary to the expectation that terminal changes would be rare. The two orders agree within 2.13×10⁻¹⁰ for the quartic predictions that stay in one interval.

The independent audit sums complex phase increments with extended precision, evaluates five-point Lagrange weights and interpolates by direct interval lookup. It finds first-site late errors below 1.20×10⁻⁷ and first-site terminal errors below 3.10×10⁻⁸ for both signs. The original .05 endpoint miss remains. Every arm uses the same detector noise in this test. See R1470 for independent measurements.
