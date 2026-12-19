set -eu
export OPENBLAS_NUM_THREADS=1
cd /public-tools/r497
for style in long cal wide;do
 case "$style" in
 long) pids="481282,481283"; expect=72;;
 *) pids="482229,482230"; expect=36;;
 esac
 while ps -p $pids -o args=|grep -q 'python3 .*\.py';do sleep 45;done
 n=$(find . -maxdepth 1 -name "${style}_*.npz"|wc -l)
 echo "finished $style $n/$expect"
 python3 archive.py "$style"
 python3 read.py "${style}_*.npz" >"$style.csv"
 python3 verify.py "$style"
done
python3 summary.py mom cal wide >summary.txt
