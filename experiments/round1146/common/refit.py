from verify import *
import common
sys.path.insert(0,'../../round1108/path')
from scan import nesting
@lru_cache(None)
def dataset(name):
 group,tag=name.split(':')
 source=dict(middle='1148/space',time='1140/wide',half='1147/wide' if tag=='wide' else '1138/spatial',joint='1152/axial' if tag=='axial' else '1150/wide')
 c=Path('../../round'+source[group]+'/compact')
 q=np.load(c/(tag+'-modes.npz'))['nominal']
 p=phase(q[:,5]+1j*q[:,6])
 v=np.load(c/(tag+'.npz'))['params'][3]
 return p,np.arange(len(p))*np.sqrt(1-v*v)
common.raw=dataset
cycle.__globals__['raw']=dataset
def run(g):
 group=[g+':'+k for k in ('rest','axial','wide')]
 rows=[]
 for n in group:
  for k in group:
   if n==k:continue
   p,t=dataset(n);q,s=dataset(k)
   r=nesting(p,q,t,s,1000)
   print('nesting',n,k,r,flush=True)
   rows.append(dict(outer=n,inner=k,**dict(zip('ppm a b i j A B left right'.split(),r))))
 with open('nest-'+g+'.csv','w') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 key='refit'+g
 search(key,group)
 prefix='tables/'+key+'-f'
 low,high=map(int,Path(prefix+'.bracket').read_text().split())
 lb=cycle(Path(prefix+str(low)+'.cycle'),False)
 assert low<lb<=high+1e-6
 d=np.load(prefix+str(high)+'.npz')
 for n in group:
  p,t=common.get(n)
  result=table_score(np.interp(p,d['x'],d['y']),t)
  assert result[0]<=high+1e-5
  print(n,'lower',lb,'upper and worst',high,result)
if __name__=='__main__':
 for group in sys.argv[1:]:run(group)
