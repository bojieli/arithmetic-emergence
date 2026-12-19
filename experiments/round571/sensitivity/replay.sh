set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for script in predict freeze finite restart check small core lag pole coupled; do
  case $script in predict) out=estimates;; freeze) out=frozen;; *) out=$script;; esac
  python3 $script.py > $out.txt
done
python3 discrete.py .0001 .0125 .025 .05 >discrete.txt
python3 modified.py >modified.txt
python3 launchbuild.py
python3 launch.py >launch.txt
if [ "${RECOMPUTE_RADIAL:-0}" = 1 ]; then
  sh dyn.sh
  sh long.sh
fi
python3 dyneval.py >dynamics.txt
python3 boost.py >boost.txt
python3 longscore.py >longscore.txt
python3 modscore.py >modscore.txt
python3 launchscore.py >launchscore.txt
python3 compare.py >results.txt
python3 rest.py >rest.txt
python3 correct.py >correct.txt
python3 contrast.py >contrast.txt
python3 common.py >common.txt
python3 dual.py >dual.txt
