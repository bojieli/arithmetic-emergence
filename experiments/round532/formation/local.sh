set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
$py pilot.py > pilot.txt
$py train.py > train.txt
$py score.py > summary.txt
$py regress.py > regress.txt
$py qscore.py > quotients.txt
$py score2.py > summary2.txt
$py permute.py > permutation.txt
$py sensitivity.py > sensitivity.txt
$py verify.py > verification.txt
