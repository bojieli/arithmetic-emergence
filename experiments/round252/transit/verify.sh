set -eu
shasum -a 256 *.bin *.log >raw.sha256
shasum -a 256 coarse.json middle.json fine.json *-comparison.json >result.sha256
sh replay.sh
