set -eu
python3 unpack.py
for file in analysis channel frequency verify orient parity sensitivity dispersion; do
 python3 "$file.py" >"$file.replay.txt"
done
python3 score.py >scores.replay.txt
python3 score.py quick >summary.replay.txt
