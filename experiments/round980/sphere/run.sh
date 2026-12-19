set -eu
for s in weak mixed pure;do
 ../../round408/clocks/.venv/bin/python predict.py "$s" .5 .0625 720 >"$s.log" &
done
wait
cat weak.log mixed.log pure.log
shasum -a256 predict.py protocol.md weak.txt mixed.txt pure.txt >freeze.sha256
