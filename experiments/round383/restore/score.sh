set -eu
cd "$(dirname "$0")"
mkdir -p data
for r in 1 2; do
  cp ../threshold/data/{r${r}_c10_a12_rest,t${r}_12_250_0_0}.dat data
  ssh cloudml2 "cd $(cat host$r) && tar cf - r*.dat" |tar xf - -C data
done
d=$(ssh cloudml 'mktemp -d /dev/shm/compare383.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - score.py data |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 score.py" >result.txt
cat result.txt
