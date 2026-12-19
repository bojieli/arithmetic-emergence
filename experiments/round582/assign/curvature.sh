set -eu
tar -cf - curvature.py |ssh cloudml3 'cd /public-tools/r582; tar -xf -; python3 curvature.py'
ssh cloudml3 'cd /public-tools/r582; tar -czf - data/*common*2100*.txt'|tar -xzf -
