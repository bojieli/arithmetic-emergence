set -eu
cd "$(dirname "$0")"
ssh cloudml2 "cd $(cat host);python3 -" <score.py >results.txt
cat results.txt
