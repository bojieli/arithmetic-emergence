# The leading spatial corrector does not reproduce P's clock error

The [calculation](sample.py) samples the R969 primitive at the measured R36 center by the same six-point rule used on fields. Multiplying by the nominal signed velocity and by the rest time derivative estimates the correction for an ideal boost. Removing this term with the measured time derivative gives a separate check. Both omit radial gradients of a deformed body and any dynamical scattering. These are offline diagnostics using time samples on both sides.

For P the predicted odd overlap shift is −.201 ppm. The measured odd error after subtracting the small odd part of the velocity prediction is −9.915 ppm. Subtracting the channel correction leaves −10.521 ppm. For the launch projection the corresponding three numbers are +.075, −8.413 and −8.481 ppm. The average projected error is small already, +.765 ppm before and +.561 after. Neither P readout passes both criteria. W overlap has an odd error of −.293 ppm and corrected −.022. Cubic and seventh-order time interpolation for the derivative agree within .002 ppm on these cases.

This is a retrospective check of W and P. It tests the local boost ansatz only. Run sample.py under the R408 environment for scores (`latest.log`). R991 reports odd rates without subtracting the velocity prediction.
