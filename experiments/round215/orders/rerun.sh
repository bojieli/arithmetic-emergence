set -eu
cd "$(dirname "$0")"
src=$PWD
for i in 3-1 4-1 6-1 12-1 6-2 12-2 2-1;do
 (cd "$1/$i"; echo "$i"; cat record.sha256; python3 "$src/repair.py"; python3 "$src/score.py" "${i%-*}" "${i#*-}")
done >repaired.txt
