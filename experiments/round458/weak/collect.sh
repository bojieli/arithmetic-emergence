set -eu
ssh cloudml3 'cd /public-tools/r458; test "$(wc -l <large.log)" -eq 13 && python3 measure.py' >large_results.txt
ssh cloudml3 'cd /public-tools/r458; python3 windows.py' >windows.txt
ssh cloudml3 'cd /public-tools/r458; python3 ratios.py' >ratios.txt
ssh cloudml3 'cd /public-tools/r458; python3 check.py' >check.txt
ssh cloudml3 'cd /public-tools/r458; tar czf - distant_*.txt refine_*.txt control_*.txt torque_*.txt' >extra.tar.gz
tar tzf extra.tar.gz
