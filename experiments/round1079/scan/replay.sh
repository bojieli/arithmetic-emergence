set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
if [ "${1:-}" = fetch ]; then
 "$py" fetch.py >progress.tmp
 mv progress.tmp progress.log
 cat progress.log
fi
"$py" score.py >scores.log
"$py" certify.py >certificates.log
cat scores.log certificates.log
"$py" check.py >check.log
"$py" chart.py
"$py" sensitivity.py >sensitivity.log
