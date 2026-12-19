set -eu
clang++ -O3 -ffast-math -std=c++17 test.cpp -o test
./test 2 .125 4000 >base.txt &
./test 2 .0625 4000 >time.txt &
./test 1 .125 4000 >space.txt &
./test 1 .0625 4000 >fine.txt &
wait
py=../../round408/clocks/.venv/bin/python
"$py" instrument.py
cp ../../round675/open/init.bin .
clang++ -O3 -ffast-math -std=c++17 charge.cpp -o charge
clang++ -O3 -ffast-math -std=c++17 record.cpp -o record
clang++ -O3 -ffast-math -std=c++17 free.cpp -o free
./test 1 .0625 1500 .1 > outward.txt &
./test 1 .125 1500 .1 > fastout.txt &
./charge 22 10 .5 160 1.15 180 .06 1 > cartesian.txt &
./charge 22 10 .25 160 1.15 180 .06 1 > cartdt.txt &
wait
./free 1 .0625 1500 > free.txt &
./free 1 .0625 1500 .1 > freeout.txt &
./record 1 .0625 1500 > /dev/null
mv source.bin inward.bin
./record 1 .0625 1500 .1 > /dev/null
mv source.bin expanded.bin
wait
"$py" score.py > summary.txt
"$py" cartscore.py > cartcheck.txt
"$py" retarded.py > projection.txt
"$py" compare.py > sponge.txt
"$py" freescore.py > freecheck.txt
rm inward.bin expanded.bin
