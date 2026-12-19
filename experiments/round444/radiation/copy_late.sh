set -eu
ssh cloudml3 'cd /public-tools/r444; test "$(wc -l <late.log)" -eq 8 && python3 late_score.py' >late_results.txt
ssh cloudml3 'cd /public-tools/r444; tar czf - late_*.txt' >data/late.tar.gz
tar tzf data/late.tar.gz
