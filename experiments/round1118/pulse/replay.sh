set -eu
cd "$(dirname "$0")"
p=../../round408/clocks/.venv/bin/python
shasum -a 256 -c frozen.sha256
sh run.sh >run.log
sh extend.sh
sh control.sh
sh refine.sh
"$p" score.py >results.log
"$p" control.py >control.log
"$p" plot.py
rsvg-convert pulse.svg -o pulse.png
