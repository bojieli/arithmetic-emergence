set -eu
for k in small medium fine;do cp ../../round220/extended/$k.bin ../../round220/extended/$k.json .;done
shasum -a 256 *.bin small.json medium.json fine.json >data.sha256
python3 predict.py
shasum -a 256 comparison.json >result.sha256
sh replay.sh
