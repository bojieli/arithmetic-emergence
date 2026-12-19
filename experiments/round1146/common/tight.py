from verify import *
rows=[]
for mode in ['f','s']:
 f='tables/joint-'+mode
 lo=int(Path(f+'.bracket').read_text().split()[0])
 lower=cycle(Path(f+str(lo)+'.cycle'),mode=='s')
 margin=1e-5
 while margin<=.1:
  key='tables/tight-'+mode
  if solve(cases['joint'],lower+margin,key,mode=='s'):break
  margin*=10
 else:raise RuntimeError
 d=np.load(key+'.npz');x=d['x'];y=d['y']
 rates=np.diff(y)/np.diff(x)
 print(mode,'slope min max median p99',min(rates),max(rates),np.median(rates),np.percentile(rates,99))
 for name in cases['joint']:
  p,t=get(name)
  z=np.interp(p,x,y)
  w,i,j,v,n=table_score(z,t)
  assert w<=lower+margin+1e-5
  print(mode,name,'lower and verified worst',lower,w)
  rows.append(dict(mode=mode,record=name,lower=lower,upper=w,i=i+2000,j=j+2000,signed=v))
with open('tight.csv','w') as g:
 w=csv.DictWriter(g,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for n in ['f370','s398']:
 print('margins',n)
 for line in Path('tables/joint-'+n+'.cycle').read_text().splitlines():
  kind,a,i,b,j=line.split()
  p,t=raw(a);q,s=raw(b)
  print(kind,a,i,b,j,q[int(j)]-p[int(i)],s[int(j)]-t[int(i)])
