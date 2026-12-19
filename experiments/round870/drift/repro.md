## Reproduction and files

Run `bash replay.sh` to regenerate the analysis from saved arrays or `bash replay.sh full` to rerun all new radial evolutions as well. Use the R408 Python environment or set PYTHON to a NumPy/SciPy Python executable. The full run compiles only local CPU code. It uses the shared local R858 source, profiles, graph and archives, and writes within this directory. Storage for new records is about 41 MB.

* study.py, multi.py, joint.py and trim.py estimate frequency shifts using direct spectral peaks, multichannel peaks, explicit sidebands and moving time windows. Results are in spectral.txt, multi.txt, joint.txt and trim.txt.
* harmonic.py, breath.py and leak.py test phase and amplitude decomposition, crossing-based estimates and synthetic modulation. harmonic.txt columns after the interval are trend variation, real and imaginary parts of δR/R and δC/C, clock oscillation amplitude, residual fractions using phase only and both, and phase-only contribution magnitude.
* finite.py, nonlinear_check.py, matching.py and quarter.py cover opposite finite pulses and the amplitude control. See nonlinear.txt, matching.txt and quarter.txt.
* shape.py, shaperun.py, cancel.py, rank.py, shapenl.py and shapetest.py implement the cancellation control. cancel.txt reports each input separately followed by the fixed linear combination. rank.txt and shapetest.txt give the independent row and nonlinear tests.
