#!/bin/bash
# Run inside a clean cloudml working directory with the files from this folder
# and source1/profile20.bin and source2/profile20.bin from round382/neutral.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1
bash run.sh
python3 score.py >results.txt
for dir in pulse aligned aligned/half;do
 mkdir -p "$dir"
 cp pulse.cpp pulse.py "$dir/"
 ln -s "$PWD/source1" "$PWD/source2" "$dir/"
done
(cd pulse && bash ../runpulse.sh && python3 pulse.py >pulse.txt)
sed 's/for h in .2 .1/for h in .1/;s/dt=.02/dt=.01/;s/0 1 .5 1.5 -.5/0 1/' aligned.sh >aligned/half/half.sh
cp aggregate.py compare.py aligned/
(cd aligned && bash ../aligned.sh && python3 pulse.py >aligned.txt && python3 aggregate.py >summary.txt)
(cd aligned/half && bash half.sh && python3 pulse.py >half.txt)
(cd aligned && python3 compare.py >compare.txt)
