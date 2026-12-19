set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
folder=$(mktemp -d)
trap 'rm -f "$folder/medium";rmdir "$folder"' EXIT
clang++ -O3 -ffp-contract=off -std=c++17 medium.cpp -o "$folder/medium"
for d in 1 2 4 8 16;do
 echo "starting $d";date -u
 "$folder/medium" "$d" 160 -1 0 >"b$d.dat"
 if [ "$d" -le 4 ];then
  for a in .0002 -.0002 0;do
   "$folder/medium" "$d" 160 .032 "$a" >"e$d-$a.dat"
   if [ "$d" -eq 1 ];then "$folder/medium" 1 160 .016 "$a" >"half-$a.dat";fi
  done
 fi
 if [ "$d" -eq 4 ];then "$folder/medium" 4 240 -1 0 >large.dat;fi
done
date -u
