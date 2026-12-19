set -eu
sh run.sh
sh fine.sh
sh controls.sh
sh metrics.sh
sh fetch.sh
python3 test.py >test.txt
python3 checkforce.py >checkforce.txt
sh nonlinear.sh
python3 score.py >score.txt
sh radiate.sh
python3 orbit.py >orbit.txt
