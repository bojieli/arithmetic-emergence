# R4 every-unit readout

Follow-up on R56/write. Sparse observations at +96, +108, +120 passed the preregistered physical and binary criteria in all nine expanded R4 settings. Every case missed at +60. Test the same deterministic preparations with readouts at every integer time from 0 to 120 after writing. No new launch parameter or adaptive selection. This is a denser measurement of those trajectories rather than independent replication.

Use all three directions and the extended 500 × 150 × 500 grid of R56, moving carrier and matched blank, both signs, unshifted phase zero, unshifted phase π/3 and positive Y displacement one with phase π/3. Keep the reference and original decisions. At time t let Z = 2 s D_test / (exp(iφ) D_pilot), where s is the true sign for scoring only. The detector guesses the sign using the uncorrected real projection. Record the following over all 121 samples and separately over +96 through +120 inclusive.

* For each sign count wrong or zero projection samples, transitions between opposite decoded signs in consecutive samples and longest contiguous runs of nonpositive signed projection. For the matched reader a weak sample is Re Z ≤ .25 or |D_pilot| < .0004. Report each sign's weak count and longest weak interval and the corresponding simultaneous pair decision.
* Measure circular coherence as |mean(Z/|Z|)|. Report circular bias and RMS principal wrapped phase error against zero. Identify zero magnitudes separately. A large coherence alone can reflect constant phase bias.
* At every time where all three radius-five apertures are disjoint and the moving ball is clear of the initial write support, apply the R56 physical criterion and the additional absolute twofold ratio against matched blank. Report joint successes, longest contiguous failures and intervals. Score the entire late window explicitly. No scoring by an optimally chosen observation time.

An interval of k failed integer reads means k consecutive samples at unit spacing. It is not a guarantee that every intermediate integration tick failed. The pilot remains an external phase reference.
