set -eu
for name in coarse middle coarse104 middle104 fine104;do cp "../../round200/refined/$name.json" .;done
shasum -a 256 coarse.json middle.json coarse104.json middle104.json fine104.json >measured.sha256
python3 compare.py
shasum -a 256 comparison.json >comparison.sha256
sh replay.sh
