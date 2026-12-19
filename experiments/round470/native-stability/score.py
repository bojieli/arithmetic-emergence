import glob,math
for f in sorted(glob.glob('*.txt')):
 d=[list(map(float,l.split())) for l in open(f).readlines()[1:]]
 if not d or len(d[0])!=4:continue
 norm=d[0][1]
 print(f,d[-1][0],*[round(max(r[i] for r in d)/d[0][i],5) for i in [1,2]],'last',round(d[-1][1]/norm,5),'at',max(d,key=lambda r:r[1])[0])
