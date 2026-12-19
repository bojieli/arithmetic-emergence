set -eu
sh run.sh
sh scan.sh
sh launch.sh
sh long.sh
sh match.sh
sh save.sh
sh far.sh
sh untaper.sh
python3 check.py >check.txt
python3 flux.py >flux.txt
sh below.sh
sh strong.sh
python3 strongscore.py >strongscore.txt
sh dip.sh
python3 dipscore.py >dipscore.txt
sh coherent.sh
python3 cohscore.py >cohscore.txt
