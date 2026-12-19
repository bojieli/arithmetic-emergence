set -eu
python3 compare.py
shasum -a 256 *.dat *.log compare.py slab.json replay.sh >raw.sha256
shasum -a 256 results.json final.json >replay.sha256
sh replay.sh
