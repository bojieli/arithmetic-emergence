set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
"$py" primitive.py
sed 's/step<=64||(!(step%8)\&\&step<=256)||(!(step%64)\&\&step<=2048)||!(step%1000)/step<=256||(!(step%32)\&\&step<=2048)||!(step%250)/' primitive.cpp >fine.cpp
sed 's/if(now){/if(now>256){/' fine.cpp >late.cpp
for v in bound fine late; do
 clang++ -std=c++17 -O3 -ffast-math -mcpu=native "$v.cpp" -o "$v"
 dest="$v"
 if [ "$v" = bound ]; then dest=bounds;fi
 "./$v" <../../round819/relax/init.bin >"$dest.txt"
done
"$py" witness.py >witness.txt
