# Does the prior neutral exposure explain the late error?

On eight M and P source comparisons, evaluating the charged response on a receiver already exposed to the neutral wave reduces late RMS error only from 6.473 to 6.098 ppm. The D240 M−W error for M as source changes from −9.746 to −9.743 ppm. In the post window the change worsens RMS from 1.472 to 1.922 ppm. The radial nonlinear direct solution agrees with R954 within .003 microtime across the records. [Protocol](protocol.md) and all rates (`latest.log`).

With the R937 point return held fixed, omitting the charged incident channels entirely gives late RMS 1.803 and post RMS 1.739 ppm. This is a retrospective comparison. R899 independently detects phase-sensitive effects earlier, so neglecting those channels throughout the history would lose a real signal. R948 tests whether the direct prediction overstates their late amplitude or shifts their phase. Angular structure and source feedback are absent from the updated direct response. All variants here use the R928 radial grid with dt=.125. R955 showed step sensitivity particularly in the P-receiver post window.

Run sh launch.sh and then compare.py with the R408 environment. The output columns in order give full linear, nonlinear neutral with unchanged charged response, both changes, scalar alone and finite scalar alone. Residuals use one-way minus measured minus R937.
