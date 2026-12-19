set -eu
export OPENBLAS_NUM_THREADS=1
for spec in '13 first' '13 second' '11 opposite' '13 both';do
(
set -- $spec
p=$1
id=p${p}_0.9493895_0.2_160_${2}_4
if test -f "$id.npz"; then
python3 prep.py "$id.npz" .4 $id.bin
./wave$p .4 .02 2400 <$id.bin > ${id}_.4_.02.dat
./ch$p .4 .02 1600 <$id.bin > ${id}_.4_.02.chan
fi
) &
done
wait
