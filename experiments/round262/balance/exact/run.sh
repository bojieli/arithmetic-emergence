set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
shasum -a 256 -c solver.sha256
for h in "$@";do
 date -u
 COPYFILE_DISABLE=1 tar -cf - radial.hpp solver.cpp | ssh cloudml "set -eu;d=\$(mktemp -d);cd \$d;trap 'rm -f radial.hpp solver.cpp g;cd /;rmdir \$d' EXIT;tar -xf -;g++ -O3 -ffp-contract=off -fopenmp -std=c++17 solver.cpp -o g;OMP_NUM_THREADS=12 timeout 2400 ./g $h" >"flux$h.part"
 mv "flux$h.part" "flux$h.dat"
done
