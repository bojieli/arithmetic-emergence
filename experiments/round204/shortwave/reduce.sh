set -eu
shasum -a 256 -c reduced.sha256
folder=$(mktemp -d)
trap 'rm -f "$folder/solver";rmdir "$folder"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 reduced.cpp -o "$folder/solver"
for spec in ".1 512" ".1 1024" ".025 512";do
 set -- $spec
 for wave in 0 4 2 1 0.5;do
  if [ "$2" = 1024 ] && [ "$wave" != 0 ] && [ "$wave" != 4 ];then continue;fi
  date -u;echo "$1 $wave $2"
  "$folder/solver" "$1" 56 .05 "$wave" "$2" >"v$1-$wave-$2.dat"
 done
done
