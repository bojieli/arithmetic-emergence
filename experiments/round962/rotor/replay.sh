set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/{bound,words.txt,allwords.txt} "$tmp"/bound "$tmp"/words.txt "$tmp"/allwords.txt && rmdir "$tmp"' EXIT
$py proof.py >states.txt
$py single.py >single.txt
$py pert.py >pert.txt
$py pulse.py >pulse.txt
$py words.py "$tmp/words.txt" >words.log
cmp words.txt "$tmp/words.txt"
$py cuts.py "$tmp/allwords.txt" >cuts.log
cmp allwords.txt "$tmp/allwords.txt"
if [ "${SLOW:-0}" = 1 ]; then
    clang++ -O3 -std=c++17 ../../round942/front/bound.cpp -o "$tmp/bound"
    "$tmp/bound" <words.txt >bound.log
    "$tmp/bound" <allwords.txt >check.log
fi
