set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/r"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 run.cpp -o "$tmp/r"
"$tmp/r" > data.txt
sed '/^int main/i\
#include "check.hpp"
 /double gain=/a\
 auto old=gen;auto saved=cache;if(m<=9\&\&(q==0||q==1||q==m||q==m+1))full(edges,m,n,q,N,truth,t,den,g);cache=saved;gen=old;continue;
' run.cpp | c++ -std=c++17 -O3 -x c++ - -o "$tmp/r"
"$tmp/r" > direct.txt
python3 score.py > summary.txt
cat summary.txt
