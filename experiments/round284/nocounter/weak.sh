set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c weak.sha256
for h in "$@";do
 date -u
 COPYFILE_DISABLE=1 tar -cf - weak.cpp | ssh cloudml "set -eu;d=\$(mktemp -d);cd \$d;trap 'rm -f weak.cpp g wave.ray wave.dat;cd /;rmdir \$d' EXIT;tar -xf -;g++ -O3 -ffp-contract=off -fopenmp -std=c++17 weak.cpp -o g;OMP_NUM_THREADS=12 timeout 1800 ./g $h 84 .05 0 >wave.dat 2>wave.ray;cat wave.dat;cat wave.ray" >"wave.part"
 tail -14 wave.part >"r0-$h.ray"
 python3 -c 'import sys;sys.stdout.writelines(open("wave.part").readlines()[:-14])'  >"r0-$h.dat"
 rm -f wave.part
done
python3 predict.py
