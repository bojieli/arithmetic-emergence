#!/bin/sh
set -eu
cd "$(dirname "$0")"
exe=$(mktemp)
trap 'rm -f "$exe"' EXIT
python3 -B broad.py
python3 -B - <<'PY'
from pathlib import Path
s=Path('broad.cpp').read_text()
point=s.rindex(' for(int j=1;j<=n;j++)old[j]')
s=s[:point]+' for(int j=1;j<=n;j++){a[j]*=sqrt(1.4);b[j]*=sqrt(.6);}\n'+s[point:]
Path('heavy.cpp').write_text(s)
PY
c++ -O3 -std=c++17 heavy.cpp -o "$exe"
trial(){
 name="heavy$1";shift
 echo "$name"
 "$exe" "$@" 24000 3200 550 0 > "$name.raw"
 gzip -nf "$name.raw"
}
for grid in std refined larger;do
 case "$grid" in
 std) set -- 1.25 1 6000 ;;
 refined) set -- .8 .625 6000 ;;
 larger) set -- 1.25 1 12000 ;;
 esac
 for d in 1 -1;do
  trial "${grid}${d}p0" "$d" 1 0 "$@"
  trial "${grid}${d}a" "$d" 0 0 "$@"
  if [ "$grid" = std ];then
   for a in .5 1 1.5;do trial "${grid}${d}p${a}" "$d" 1 "$a" "$@";done
  fi
 done
 trial "${grid}b" 0 1 0 "$@"
done
