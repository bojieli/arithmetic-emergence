set -eu
shasum -a 256 validation.bin validation.log fine.bin fine.log >raw.sha256
shasum -a 256 validation.json fine.json summary.json >result.sha256
sh replay.sh
