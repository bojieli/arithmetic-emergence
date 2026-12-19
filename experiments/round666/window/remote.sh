set -eu
d=/public-tools/r666/round666/window
cd ../..
export COPYFILE_DISABLE=1
tar -cf - round641/native/pencil.py round594/static/stationary.py round571/sensitivity/{discrete,finite}.py round486/mixed/{mixed.py,rawm0.4*.npz} round666/window/{core_*.npz,*.py}|ssh cloudml3 "mkdir -p /public-tools/r666 && cd /public-tools/r666 && tar -xf -"
mier-connect ssh cloudml3 -- "cd $d;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; python3 secondary.py >secondary.txt & p=\$!; python3 control.py >control.txt;wait \$p"
cd round666/window
scp -O "cloudml3:$d/*txt" "cloudml3:$d/pole*.npz" "cloudml3:$d/core*800.npz" "cloudml3:$d/core*_0.5_500.npz" .
