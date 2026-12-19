set -eu
cd "$(dirname "$0")"
d=$(cat arithhost)
COPYFILE_DISABLE=1 tar cf - blind.py window.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 window.py" >window.txt
cat window.txt
