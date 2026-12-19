import glob,math
for f in sorted(glob.glob('run-*.txt')):
 rows=[list(map(float,r.split())) for r in open(f)]
 assert len(rows)==301 and all(math.isfinite(x) for r in rows for x in r)
 assert all(r[0]==8*i for i,r in enumerate(rows))
 print(f,*[max(abs(r[i]) for r in rows) for i in (1,2,3)],*[round(min(r[j] for r in rows[:n+1]),6) for n in (96,300) for j in [4,5,6]])
