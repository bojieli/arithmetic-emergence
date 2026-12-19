set -eu
for f in protocol weak phase phase-code closure closure-initial closure-revision raw;do shasum -a 256 -c "$f.sha256";done
python3 build.py
shasum -a 256 -c weak.sha256
python3 predict.py
python3 phase.py
python3 closure.py
shasum -a 256 -c result.sha256
