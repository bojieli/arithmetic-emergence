# Separating the transverse box from the internal period

Cross transverse widths 160 and 320 with periods 40 and 80. All runs have axial length 241. The largest update has 1,974,272,000 real amplitudes. Use the duration protocol with 1,440 ticks. The reference has width 320 and period 80.

Changing width at period 80 produced no discrepancy detectable at threshold $10^{-8}$ in the signed interaction. Changing period to 40 gave a trailing waveform error of 20.4% through tick 240 and 62.3% through tick 480. Holding the axial length fixed does not test axial convergence. Neither period is known to suffice at late times. The phase per square at fixed harmonic number changes with period.

Use nvcc -O3 --fmad=false -arch=sm_90 on sweep.cu. Concatenate four runs with integer arguments 0 through 3 in order. Python3 run.py analyzes the recorded samples.txt.
