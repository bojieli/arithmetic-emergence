set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c hashes.txt
python3 shape.py >shape.txt
python3 dynamic.py >dynamic.txt
python3 equil.py >equil.txt
if [ "${RERUN:-0}" = 1 ]; then
 sh run.sh
 sh extras.sh >extras.log
 sh checks.sh >checks.log
 sh curvature.sh >curvature.log
 python3 sp.py >sp.log
 python3 kernel.py >kernel.log
fi
for tag in reduced curves spfit project quad affine timewindow analyze; do
 out=$tag
 if [ "$tag" = analyze ]; then out=scores; fi
 python3 "$tag.py" >"$out.txt"
done
