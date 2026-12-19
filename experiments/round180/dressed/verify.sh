set -eu
shasum -a 256 *.bin *.log replay.sh portable.py freeze.py >raw.sha256
if [ -e compare.py ];then python3 compare.py;fi
shasum -a 256 *.json >replay.sha256
python3 freeze.py
sh replay.sh
