set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
w=0.394591845
python3 additional.py iso mass high8 $w > iso.log
om=$(awk '/matched/{print $NF}' iso.log)
(echo "mass switch $om .25 .05 6000 60 150"
echo "mass high8 $w .25 .05 6000 60 150"
echo "mass high8 $w .25 .025 6000 60 150"
echo "mass high8 $w .125 .025 6000 60 150"
echo "mass high8 $w .25 .05 6000 95 150"
echo "mass switch $w .25 .05 6000 60 150") | xargs -P6 -n8 python3 evo.py
