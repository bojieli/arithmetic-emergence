set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
"$py" generate.py
"$py" polar.py
clang++ -O3 -ffast-math -mcpu=native -std=c++17 source.cpp -o source
run(){
 name=$1;shift
 ./source "$@" <../../round654/formation/gaussian_1e-05.bin >"$name.txt" 2>"$name.wave"
}
p=../../round1087/angular/pol.bin
run wide 2 .2 150000 30000 3 0 800 .25 "$p" & one=$!
run second 2 .2 150000 30000 3 0 400 .25 p1090.bin & two=$!
run sponge 2 .2 150000 30000 3 0 400 .0625 "$p" & three=$!
run fine 1 .2 150000 30000 3 0 400 .25 "$p" & four=$!
wait "$two"
run translation 2 .2 70000 30000 1 0 800 .25 "$p"
wait "$one"
wait "$three"
wait "$four"
