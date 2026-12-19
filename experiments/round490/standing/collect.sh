set -eu
ssh cloudml3 'cd /public-tools/r490; tar czf - data/*.txt *.log' |tar xzf -
python3 score.py >scores.txt
python3 score.py quick >summary.txt
