#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export PATH=$PWD/../../round408/clocks/.venv/bin:$PATH
compute(){
 for name in "$@";do
  echo "Computing $name"
  python3 "$name.py" > "$name.txt"
 done
}
if [ "${STATIC:-0}" = 1 ];then
 compute weak equilibrium residual prepare shear locking phasetest refined poles complexpole multiple uniformpole uniformdisc ground flux fluxground native nativeflux nativedisc nativeextra otherdisc otherflux swap shifted sshear swappedphase signed signflux polelaunch launch4 stepbias partner power
fi
if [ "${EVOLVE:-0}" = 1 ];then
 # Uses cloudml3 shell, compiler and R501 profiles. Regenerate only in a fresh remote results directory to avoid cached runs.
 for s in radial tangent more detailed ultra out late seeded shifted nativetime natlong purun sx secondary; do
  bash "$s.sh" >"$s.log"
 done
fi
python3 score.py >scores.txt
compute compare tangentfit extended solo checkfit ultrafit seedfit latefit resolved nativefit nativewide extrafft shiftfit secfit
if [ -f ../../round631/extended/mixed_swap_1e-05_.1.txt ];then compute thresholds lines stepcheck;fi
