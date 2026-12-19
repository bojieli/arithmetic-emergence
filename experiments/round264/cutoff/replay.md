# Reproduction

Use Python 3 from this directory. Plotting also uses rsvg-convert.

~~~sh
set -e
for m in protocol scoring data; do shasum -a 256 -c "$m.sha256"; done
python3 certificate.py
python3 run.py
python3 figure.py
~~~

The acquisition source and input matrix are included. An authorized CUDA rerun in a copy without raw.txt uses python3 prepare.py and python3 acquire.py. The latter uses GPU 1 on cloudml via a temporary CUDA build and cuFFT. The optional generator generate.py depends on the sibling R247 sources. It is unnecessary to rerun the experiment. Each raw row gives trial, initial sign, four-tick period count, free energy per site, uniform energy, and the three launched pair energies in order from the soft wave to its two partners. A paired response is half the difference of the changes from launch, divided by the matched single-mode energy. The other nonuniform component is the residual in this decomposition. Local hashes are integrity checks without external timestamping.
