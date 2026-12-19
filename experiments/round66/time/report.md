# Refining time while holding the spatial graph fixed

We replicated the joint measurement with time steps .10 and .05 at fixed axial mesh .20. The writer scales its displacement in proportion to the step to preserve the imposed velocity impulse. Sampling times remain at intervals .20, so the finer evolution is observed at a subset of ticks. All 45,000 moving product readings passed at each refinement. The number of pairs that passed the spatial criterion at every observation from 240 through 300 stayed at 15, 5 and 0 in order of increasing speed.

The rate comparison changed. At nominal .25 the 0.1% tolerance was met by 25 pairs at the original step, 15 at half and zero at quarter. Joint passes fell from 15 to 5 to zero. With the finest step the errors lay between −.10293% and −.10229%, very close to the cutoff. Nominal .35 and .45 failed the rate test throughout, reaching about −.243% and −.506% respectively. The unperturbed controls approached −.1024%, −.2429% and −.5063%. The time discretization had partly offset the remaining bias.

This is a deterministic sensitivity study at fixed observer cadence. It does not identify the rate in a continuum limit. Run python3 run.py to score the half-step and quarter-step blocks of 180,000 records each in samples.txt. Each uses the R66 joint columns. The recorded tick index is the original observation index.
