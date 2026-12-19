set -eu
sed 's/imag(Q\*g+2\.\*S\*j)/(-5*(r+.5)*B*imag(q*z*z)-2.5*r*imag(q*q*q*z)-2.5*imag(Q*z*z*z))/' mixed.cpp >stable.cpp
clang++ -O3 -ffast-math -std=c++17 stable.cpp -o stable
sed -e 's@./mixed@./stable@' -e 's@data@stabledata@g' run.py >rerun.py
python3 rerun.py
