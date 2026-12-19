set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
if test "$#" -gt 0; then
    tmp=$(mktemp -d)
    trap 'rm -f "$tmp/params.txt"; rmdir "$tmp"' EXIT
    (cd "$tmp"; "$OLDPWD/$py" "$OLDPWD/forecast.py")
    cmp params.txt "$tmp/params.txt"
    "$py" launch.py
fi
"$py" score.py | diff -u scores.txt -
"$py" inspect_run.py | diff -u diagnostics.txt -
