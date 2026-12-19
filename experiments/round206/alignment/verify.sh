set -eu
shasum -a 256 *.log *.bin >raw.sha256
shasum -a 256 *.json >result.sha256
sh replay.sh
