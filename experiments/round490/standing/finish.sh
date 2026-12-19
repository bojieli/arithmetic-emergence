set -eu
sh fetch.sh
ssh cloudml3 'cd /public-tools/r490; gzip -c timing.txt' >timing.txt.gz
gzip -dc timing.txt.gz >timing.txt
python3 timescore.py >time-results.txt
python3 late_summary.py >late-summary.txt
