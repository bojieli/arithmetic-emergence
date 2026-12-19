set -eu
for file in protocol code score raw;do shasum -a 256 -c "$file.sha256";done
if [ -e score.py ];then
 python3 score.py
 python3 evaluate.py
 python3 compare.py
else
 if [ -e forecast.py ];then python3 forecast.py;else python3 predict.py;fi
 python3 analyze.py
fi
shasum -a 256 -c replay.sha256
python3 portable.py
