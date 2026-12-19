set -eu
cd "$(dirname "$0")"
for r in 1 2;do
 d=$(cat host$r)
 mkdir -p data$r
 ssh cloudml "cd $d && tar czf - cross.cu vary.cu profile20.bin t*_1?_*.bin t*_1?_*.dat t*_1?_*.replay t*_1?_*.json" |tar xzf - -C data$r
done
