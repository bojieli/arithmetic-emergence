set -eu
cd "$(dirname "$0")"
for h in cloudml cloudml2;do
 ssh "$h" "cd $(cat $h);tar cf - h*.dat" |tar xf -
done
d=$(cat cloudml)
ssh cloudml "cd $d;python3 - $(cat ../../round390/refine/host)" <score.py >results.txt
cat results.txt
