set -eu
cd "$(dirname "$0")"
mkdir -p data
for d in $(cat path?);do ssh cloudml "cd $d && tar cf - t*.triple t*_10_*.json t*_10_*.dat" | tar xf - -C data;done
