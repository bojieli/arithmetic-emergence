set -eu
# Place this in /public-tools/r470 beside the R466 and R478 data folders.
sh go.sh
sh follow.sh
sh strong.sh
sh converge.sh
sh saturation.sh
sh dip.sh
sh floquet.sh
python3 post.py >post.log
python3 reduce.py
python3 score.py >peaks.log
python3 rates.py >rates.log
sh extended.sh
python3 extended_score.py >extended.log
