set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
shasum -a 256 -c frozen.sha256
for t in npair2400 npair3200 nsel2400 nsel3200; do
  awk -f check.awk "$t.check" "$t.smoke"
done
$py score.py >results.log
$py compare.py >comparison.log
$py crosscheck.py >frequencies.log
$py chart.py
$py -c 'import xml.etree.ElementTree as ET;ET.parse("escape.svg")'
tail -14 results.log
