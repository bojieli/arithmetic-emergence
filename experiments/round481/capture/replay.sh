set -eu
# From this local directory with ../r466 present on cloudml3
ssh cloudml3 'mkdir -p /public-tools/r481'
tar cf - start.sh capture.cpp run.py extra.py controls.py real.py late.py stand.py standing_windows.py | ssh cloudml3 'set -e; cd /public-tools/r481; tar xf -; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; bash start.sh >launch.log; for f in extra controls real late stand; do python3 "$f.py" >"$f.log"; done'
sh fetch.sh
python3 templates.py >templates.log
python3 score.py >result.txt
python3 reflection.py >reflection.txt
