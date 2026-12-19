set -eu
sh setup.sh
sh scan.sh
sh run.sh
sh score.sh
sh focus.sh
sh bands.sh
sh refine.sh
sh lines.sh
python3 width.py >width.txt
sh long.sh
python3 longscore.py >longscore.txt
