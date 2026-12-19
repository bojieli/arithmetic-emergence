set -eu
p=../../round408/clocks/.venv/bin/python
shasum -c freeze.sha256
"$p" score.py >score.log
sed s/PchipInterpolator/CubicSpline/g score.py >spline.py
"$p" spline.py >spline.log
