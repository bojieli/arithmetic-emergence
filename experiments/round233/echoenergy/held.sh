set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'unlink "$tmp/step";unlink "$tmp/reference";rmdir "$tmp"' EXIT
c++ -std=c++17 -O3 ../../round227/joint/tangent.cpp -o "$tmp/step"
c++ -std=c++17 -O3 reference.cpp -o "$tmp/reference"
python3 held.py "$tmp/step" | "$tmp/reference" >henergy.txt
python3 heldscore.py >held.txt
