set -eu
tar -cf - extras.py|ssh cloudml3 'cd /public-tools/r582; tar -xf -; python3 extras.py'
ssh cloudml3 'cd /public-tools/r582; tar -czf - data/*2100*.txt' |tar -xzf -
