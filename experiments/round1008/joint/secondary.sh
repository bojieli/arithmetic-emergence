set -eu
P=../../round417/relational/.venv/bin/python
for hold in stripped loaded;do
 "$P" half.py l "$hold" .0625 &
 a=$!
 "$P" half.py p "$hold" .0625 &
 b=$!
 wait "$a"
 wait "$b"
done
"$P" scale.py
