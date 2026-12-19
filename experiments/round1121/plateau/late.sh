set -eu
sha256sum -c late.sha256
sed -e 's/9600\/h/17600\/h/' -e 's/8010\*stride/16020*stride/' -e 's/stride\/10/stride\/2/' plateau.cpp >long.cpp
clang++ -O3 -std=c++17 -mcpu=native long.cpp -o long
../../round408/clocks/.venv/bin/python late.py "$@" >late.log
