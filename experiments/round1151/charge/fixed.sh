set -eu
python3 build.py
sed -e 's/T+=dt\*m2/T+=dt*dt*m2/' -e 's/,S=0;/,secondary=0;/' -e 's/S+=Jz;/secondary+=Jz;/' -e 's/,S\/J0/,secondary\/J0/' charge.cpp >fixed.cpp
clang++ -O3 -ffast-math -std=c++17 fixed.cpp -o fixed
sed -e 's/data/checked/g' -e 's@\./charge@./fixed@' run.py >checked.py
python3 checked.py >checked.log
