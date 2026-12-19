# Long-time fate of the forced zero mode

Continue N=400 and N=600 on the κ=.25 tuned checkerboard to 8192 ticks at unit integrated additive source, signs both ways and no drive. Keep the spatial mean and the axial, face and body diagonal field every tick. Test the spatial mean against linear response to the average source under the same ramp. Report first >1%, >10% relative deviations after tick 256, peak and late deviations. Measure periodic image contamination of the local field independently. The growing zero mode makes perturbation theory questionable at late times. A larger volume can delay this. No assumptions of convergence to the static profile.

## Measurements and limitations

The unit-drive mean first departed by more than 10% at 3824 and 5680 ticks respectively, sampled every 16 ticks. At tick 8192 the smaller box gave 0.059 against 2.522 from linear response, the larger 0.351 against 0.747. The sign difference isolates the odd response. These measurements rule out extrapolating the finite-time linear mean indefinitely in those boxes. They do not determine the infinite-volume limit.

The archive retains logs and two .axial files containing exactly ten original axial samples per sign per tick, in radius order, one step below and above each target radius for the two driven runs. Full arrays also covered two diagonals and zero drive. When present, run.py re-extracts the samples from those arrays. The gradient diagnostic here uses only the axis.

Run python3 run.py in this folder. The parent verify.py replays the archived analysis in a temporary directory. The separate launch.sh script and test.cu contain the CUDA acquisition procedure.
