set -eu
p=$(ssh cloudml 'mktemp -d')
trap 'ssh cloudml "rm -f $p/check $p/evolution.cpp; rmdir $p"' EXIT
ssh cloudml "cat >$p/evolution.cpp" <evolution.cpp
ssh cloudml "cd $p && g++ -dM -E -x c++ /dev/null |grep __LDBL_MANT_DIG__ && g++ -O3 -std=c++17 evolution.cpp -o check && ./check" <requests.txt >wide.txt
