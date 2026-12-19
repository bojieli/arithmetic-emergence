set -eu
shasum -a 256 -c saturation.sha256
shasum -a 256 -c additional.sha256
folder=$(mktemp -d)
trap 'rm -f "$folder/medium";rmdir "$folder"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 corrected.cpp -o "$folder/medium"
for d in 1 2 4 8 16;do
 echo "starting $d";date -u
 "$folder/medium" "$d" 160 -1 0 >"c$d.dat"
 if [ "$d" -eq 4 ];then "$folder/medium" 4 240 -1 0 >clarge.dat;fi
 if [ "$d" -eq 8 ];then
  for a in .0002 -.0002 0;do "$folder/medium" 8 160 .032 "$a" >"e8-$a.dat";done
 fi
done
date -u
