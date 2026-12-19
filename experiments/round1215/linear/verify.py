from score import *
def read(name):return list(csv.DictReader(open(name+'.csv')))
def select(rows,**kw):
 return next(x for x in rows if all(x[k]==str(v) for k,v in kw.items()))
def gap(p,q):return max(abs(float(p[k])-float(q[k])) for k in ('first','second','gap'))
allruns=read('scores')
print('Max normalized energy-work residual',max(float(r['work']) for r in allruns))
print('Max post-release straight discrepancy',max(float(r['straight']) for r in allruns))
panel=read('width')
worst=0
for row in panel:
 if row['h']=='0.0625':
  ref=select(panel,h=.125,**{k:row[k] for k in ['kind','W','end']})
  assert row['passed']==ref['passed'],row
  worst=max(worst,gap(row,ref))
print('All width decisions consistent across meshes, max peak change',worst)
for k in (1,2):
 print('drive',k)
 for end in [208,360]:
  a=[select(allruns,h=h,d=d,W=12,kind=k,end=end) for h,d in [(.25,4),(.125,4),(.0625,4),(.125,8)]]
  print('end, W12 first mesh change, second, time change',end,gap(a[0],a[1]),gap(a[1],a[2]),gap(a[1],a[3]))
  assert all(x['passed']=='1' for x in a)
  checks=[select(read('controls'),h=.0625,W=12,kind=k,end=end,test=name) for name in ('original','spectral')]
  print('spectral reconstruction peak discrepancy',gap(*checks))
  assert gap(*checks)<.01
 for K in (1,2):
  z=np.load(path(4,4,12,k));q=z['q'];amp=field(q,K)
  i=512
  v=q[i,4];m=mass(K);x=select(read('spectra'),k=K,W=12,kind=k,h=.0625)
  p=float(x['mu']);r=np.arcsinh(c*p/m);s=np.arctanh(v/c)
  print('harmonic, k mean, continuum plane ppm, release displacement factor',K,p,1e6*(np.cosh(r-s)-1),abs(amp[i]/amp[0]))
  assert abs(abs(amp[0])-1)<1e-10
q=read('comparison')
assert all(x['count']==x['count_old']==x['count_new']=='17955' for x in q)
for k in (1,2):
 for A in (1,.25,.0625):
  row=select(q,h=.125,kind=k,a=A,sign=1)
  print('R1211 vs linear max change',k,A,max(float(row[x]) for x in ['max_change1','max_change2','max_change_gap']))
