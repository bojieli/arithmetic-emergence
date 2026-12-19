set -eu
py=../../round408/clocks/.venv/bin/python
"$py" newproject.py 0 && "$py" -u mixed.py 0 >single.txt &
p=$!
"$py" newproject.py .5 && "$py" -u mixed.py 1 >mix.txt
wait "$p"
shasum -a 256 single_*.npz mix_*.npz >mixed.sha256
