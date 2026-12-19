set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
if test "$#" -gt 0; then
 "$py" profiles.py | diff -u profiles.txt -
 "$py" -c 'from run import *; [path(*k).unlink(missing_ok=True) for k in jobs()]'
 "$py" run.py
fi
"$py" score.py | diff -u phase.txt -
"$py" summary.py | diff -u summary.txt -
"$py" extra.py | diff -u extra.txt -
"$py" verify.py | diff -u verify.txt -
shasum -a 256 -c follow.sha256
if test "$#" -gt 0; then
 "$py" -c 'from refine import *; [path(*k).unlink(missing_ok=True) for k in jobs()]'
 "$py" refine.py
fi
"$py" pair.py | diff -u pairs.txt -
"$py" fine.py | diff -u fine.txt -
