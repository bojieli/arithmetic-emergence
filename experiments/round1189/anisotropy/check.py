from compare import *
files=sorted(Path('.').glob('11??-?-*.npz'),key=lambda f:tuple(map(int,f.stem.split('-'))))
rows=[score(f) for f in files]
for row in rows:print(row['code'],*[round(float(row[k]),5) for k in ('peak','matched','whole','minstep','amp')],row['i'],row['j'])
write('panel',rows)
if '--actual' in sys.argv:
 usable=[f for f in files if (root/('-'.join(f.stem.split('-')[:2])+'.npz')).exists()]
 write('early',[row for f in usable for row in comoving(f)])
 write('errors',[residual(f) for f in usable])
