set -eu
cd "$(dirname "$0")"
for f in positive spectral;do ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <"$f.py" >"$f.txt";cat "$f.txt";done
ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <binding.py >binding.txt
