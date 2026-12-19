set -eu
cd "$(dirname "$0")"
d=$(cat host)
ssh cloudml "cd $d;python3 -" <score.py >score.txt
ssh cloudml "cd $d;tar cf - h*.dat"|tar xf -
