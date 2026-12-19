set -eu
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c method.sha256
shasum -a 256 -c linear.sha256
"$py" estimate.py >prediction.txt
"$py" linear.py >linear_prediction.txt
shasum -a 256 prediction.txt ../compact/blind.npz linear_prediction.txt >forecast.sha256
cat forecast.sha256
head -5 prediction.txt
cd ../../round583/continuous
shasum -a 256 -c method.sha256
shasum -a 256 -c bias.sha256
"$py" blind.py >prediction.txt
"$py" bias.py >bias_prediction.txt
shasum -a 256 prediction.txt ../../round579/compact/blind.npz bias_prediction.txt >forecast.sha256
cat forecast.sha256
grep primary prediction.txt
