set -eu
cd "$(dirname "$0")"
{ sed '/^for r,path/,$d' analyze.py; cat <<'PY'
for r,path in enumerate(sys.argv[1:],1):
 d=Path(path); m=np.fromfile(d/'profile20.bin',dtype='d',count=1)[0]
 a=read(d/f't{r}_12_250_0_0.bin',r,m)
 for mode in [0,1]:
    for order in [4,2]:
        print(mode,order,fit(a[2]),np.mean(model(a,m,mode,order)[210:]))
PY
} | ssh cloudml "OPENBLAS_NUM_THREADS=1 python3 - $(cat host1) $(cat host2)"
