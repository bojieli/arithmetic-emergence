set -eu
tar -cf - checks.py |ssh cloudml3 'cd /public-tools/r582; tar -xf -; python3 checks.py'
ssh cloudml3 'cd /public-tools/r582; tar -czf - data/*4200*.txt data/1.5*2100*.txt data/*2100*0.407.txt'|tar -xzf -
