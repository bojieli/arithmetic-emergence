set -eu
py=../../round408/clocks/.venv/bin/python
"$py" mixed.py -1 &
p=$!
while ! test -s wave_1j.npy || ! test -s wave_0.npy || ! test -s wave_1.npy || ! test -s wave_-1.npy ; do sleep 2; done
sleep 2
for i in 0 1 2; do "$py" mixed.py "$i" >"recv$i.log" & done
wait
for i in 3 4 5; do "$py" mixed.py "$i" >"recv$i.log" & done
wait
