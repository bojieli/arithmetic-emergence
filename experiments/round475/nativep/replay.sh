set -eu
export OPENBLAS_NUM_THREADS=1
for p in 5 7 11 13; do python3 check.py $p;done >check.txt
sh go.sh 0 .2 160 4
sh go.sh 0 .1 160 4
sh go.sh .98 .2 160 4
sh go.sh 0 .2 320 4
sh higher.sh
sh alternate.sh
sh launch.sh
sh channels.sh
sh branched.sh
sh wells.sh
python3 score.py >score.txt
python3 chscore.py >chscore.txt
python3 wellscore.py >wellscore.txt
sh late.sh
sh refine.sh
python3 event.py >event.txt
sh extend.sh
sh blend.sh
python3 delay.py >delay.txt
sh cancel.sh
python3 delay.py >delay.txt
python3 onset.py >onset.txt
