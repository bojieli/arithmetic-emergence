set -eu
cat refine.py|ssh cloudml3 'cd /public-tools/r478; cat >refine.py; OPENBLAS_NUM_THREADS=1 python3 refine.py|tee refine.log'
sed 's/q\*\.txt/b*.txt/' score.py|ssh cloudml3 'cd /public-tools/r478; OPENBLAS_NUM_THREADS=1 python3 -' >refined.txt
sed "s/glob.glob('q\*.txt')+glob.glob('v\*.txt')/glob.glob('b*.txt')/" bands.py|ssh cloudml3 'cd /public-tools/r478; OPENBLAS_NUM_THREADS=1 python3 -' >refinedbands.txt
