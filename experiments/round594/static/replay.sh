set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
sed 's/  protocol.md/  static_protocol.md/' hashes.txt |shasum -a 256 -c
shasum -a 256 -c widthhash.txt
if [ "${STATIC:-0}" = 1 ];then
 python3 stationary.py >recomputed.txt
 python3 export.py
 for p in resid weakchange extend orient cross resonance near positive collision band edges partner second nearby discrete; do
  python3 "$p.py" >"$p.txt"
 done
 python3 scaling.py >scaling.log
 python3 precision.py >precision.log
fi
if [ "${RERUN:-0}" = 1 ];then
 sh radial.sh >radial.log
 sh width.sh >width.log
 sh rerun.sh >wide.log
 sh tangent.sh >tangent.log
 sh long.sh >long.log
 sh validate.sh >validate.log
 sh matched.sh >matchedrun.log
 python3 matchedpole.py >matchedpole.txt
fi
for p in scores compare tanscore longfit matchedfit;do python3 "$p.py" >"$p.txt";done
python3 widthfit.py >widthscores.txt
python3 restfit.py axial >axial.txt
