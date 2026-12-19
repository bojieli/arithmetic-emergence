set -eu
cd "$(dirname "$0")"
p=../../round408/clocks/.venv/bin/python
for f in freeze second hold forecast external; do shasum -c "$f.sha256"; done
sh run.sh
"$p" score.py >results.log
sh dynamic.sh
"$p" compare.py >compare.log
sh predict.sh
sh truth.sh
"$p" transfer.py >transfer.log
"$p" external.py approx >external_replay.log
cmp external_replay.log external_forecast.log
shasum -c external.sha256
"$p" external.py truth >external.log
