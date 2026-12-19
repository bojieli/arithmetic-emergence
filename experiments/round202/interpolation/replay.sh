set -eu
for f in protocol code prediction;do shasum -a 256 -c "$f.sha256";done
python3 predict.py
shasum -a 256 -c prediction.sha256
if [ -f measured.sha256 ];then
 shasum -a 256 -c measured.sha256
 python3 compare.py
 shasum -a 256 -c comparison.sha256
fi
