# How long does a spatial box remain adequate?

At 1,800 updates each of the eight backgrounds and source strengths in the 80 by 80 by 81 box failed the 1% criterion. Two of eight failed at 160 by 160 by 161 and none failed at 240 by 240 by 241. At 480 ticks all passed, even at width 80. These results are relative to 320 by 320 by 321. They do not establish convergence beyond that box or time.

## Method

Apply the round 46 source at the origin and the probe displaced by −3 along W. For each of four uniform backgrounds B = 0, 0.5, 1, 2 start with B on both slices. At tick zero add source strength 1 or 0.5 and probe 0.1 at residue zero. Evolve the full five-residue real rule. For each detector sum the residues and form the combination joint − source − probe + background. Compare the last 60 updates ending at each specified horizon using relative Euclidean error pooled over detectors. The saved amplitudes have twelve significant digits, so tiny differences of nearly equal signals should be treated as numerical noise.

At width 80 the number of failures at tick 1,440 changed from four when both directions were short to three with only the transverse directions short and two with only the axial direction short. The shortest extent alone does not determine the failure count. Fixed source strength on different backgrounds also does not fix total energy. These eight cases are a parameter grid, with no population estimate implied.

The output includes 10 geometries × 4 backgrounds × 2 strengths × 4 source combinations. Compile boundary.cu with nvcc -O3 --fmad=false -arch=sm_90. Concatenate outputs with arguments 0 through 3 in that order, then gzip to samples.txt.gz. Run python3 run.py to reanalyze the archived data. This experiment varies physical box lengths at unchanged mesh spacing.
