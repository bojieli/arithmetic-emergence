# R476 • Initial exterior dominates the remaining E50 swing

At dx=2 and L=256 the orig native core's t≤1200 E50 range changes from .48557 with the R468 cutoff to .01494 after matching the center using a periodic neutral response (dt=.2). At dt=.1 it changes from .48576 to .01105, or .01498 if preserving the mean instead. This passes the prespecified factor of three at both steps. Matching the center changed the mean from .99417 to .98496. The mean-preserving control also works. The interventions change the initial energy and the static field throughout the domain. They do not independently measure the escaping energy. No physical decay rate follows from this experiment.

Run python3 build.py to generate periodic.py. The remote queue on cloudml3 GPU 7 is already active. Use sh fetch.sh to refresh and python3 score.py locally. Compare results.txt with ../../round468/native3d/results.txt. More controls and a longer run are queued.
