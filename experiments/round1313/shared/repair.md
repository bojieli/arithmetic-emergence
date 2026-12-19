# Scoring recovery, December 17

On cloudml2 GPU 4, rank 8, the first accepted observer record replaced the matrix of first-site rate errors with a scalar readout error. The next coupling then raised a TypeError. No output had been finalized by that worker. The sole analyzer change renames the matrix to rate_error. The original analyzer and manifest remain in analyze.initial.py and freeze.initial.sha256. The revised manifest verified on all four hosts. The dynamics, thresholds and random streams are unchanged.

Recomputed the ten rows of seed 121, h=1, dt=.125, probe .01 from the original raw file and matched its SHA-256 before finalizing the output. The worker chain had already advanced to R1316. On that rank only, recovery4.pid waits for R1328 GPU 4 to finish, then executes jobs.py 4 8 and skips the completed file. Check recovery4.log for its remaining five batches. Any following queue must wait for this recovery on rank 8.
