# Does a spatially extended probe recover the force in a noisy field?

Repeat disorder using the actual R73 Gaussian probe summed in space. Same four seeds, same amplitudes, same 40 ticks, both parities of the response. Primary probe radius σ=1 as in R73/force. Secondary σ=.5 and 2 with cutoff six standard deviations. Use the matched noiseless source response as a separate control. Report the directly measured positive-drive gradient and the artificial cancellation using ± drive on the same preparation. Use normalized RMS over fixed radii 8,12,16,20,24 and keep no-source residuals. For direct coupling the target is a unit-charge attraction. For squared amplitude report magnitude relative to the direct target. This applies no force to any native field object.

## Measurements and limitations

For the unit-width linear probe the worst single-trial RMS among four seeds was 1.16% at the smallest disturbance and about 115% at the largest. The paired error stayed near 0.287%. Spatial averaging strongly suppresses the local fluctuations seen by the point detector in R76 disorder. It does not make the reading independent of preparation. These are imposed force functionals evaluated at fixed positions.

The archive stores integrals.txt, the individual normalized spatial sums before the sign and radius comparisons. When the original 1.bin and 3.bin arrays are present, run.py rebuilds that file using force.cpp. Replay of the smaller archive starts after spatial integration.

Run python3 run.py in this folder. The parent verify.py replays the archived analysis in a temporary directory. The separate launch.sh script and test.cu contain the CUDA acquisition procedure.
