set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c prediction.sha256
python3 kernel.py
shasum -a 256 -c prediction.sha256
if [ -f data.sha256 ];then
 shasum -a 256 -c data.sha256
 python3 predict.py
 shasum -a 256 -c result.sha256
fi
