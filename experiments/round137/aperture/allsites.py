from aperture import *
from collections import defaultdict
import struct
def analyze():
 inp=bytearray();cases=[]
 for m,v,c in frames():
  if (isinstance(m['tag'],int) and m['t']==times(m['tag'])[0]) or (isinstance(m['tag'],str) and m['t']==6.4):
   n=len(v)//4;d=m['d']
   inp.extend(struct.pack('ii',n,d));inp.extend(v.tobytes())
   cases.append((m,v,c,n,d))
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/grid'
  subprocess.run(['c++','-O3','-std=c++17','allsites.cpp','-o',exe],check=True)
  out=subprocess.check_output([exe],input=inp)
 ix=0;groups=defaultdict(list);checks=0
 for m,v,c,n,d in cases:
  a,b,r,s=[out[ix+j:ix+2*n:2] for j in [0,1]]+[out[ix+2*n+j:ix+4*n:2] for j in [0,1]];ix+=4*n
  for k in [0,c,c-5*d,c+5*d,c+35*d]:
   for radius,aa,bb in [(2,a,b),(4,r,s)]:
    x=observe(v,d,k,radius)[0][:2]
    assert [5 if y==None else y for y in x]==[aa[k%n],bb[k%n]]
    checks+=2
  guard=bytes(x if x==b[i-5*d]==b[(i+5*d)%n] else 5 for i,x in enumerate(b))
  for label,z in [('4',r),('4strict',s),('2strict',b),('guard',guard)]:
   target=m['target']
   miss=z.count(5)
   correct=z.count(target) if target!=None else 0
   wrong=n-miss-correct
   reach=None
   if target!=None:reach=next((i-1 for i in range(n//2+1) if z[(c-i)%n]!=target or z[(c+i)%n]!=target),n//2)/(5*d)
   groups[m['tag'],label].append(dict(a=m['a'],b=m['b'],g=m['g'],n=n,correct=correct,wrong=wrong,miss=miss,reach=reach,target=target))
 assert ix==len(out)
 print('Python matched',checks)
 Path('all.json').write_text(json.dumps([[k,v]for k,v in groups.items()],separators=(',',':')))
 for (tag,label),items in groups.items():
  live=[v for v in items if v['target']!=None];null=[v for v in items if v['target']==None]
  print(tag,label,'correct,wrong,active sites',*[sum(v[k] for v in live) for k in ['correct','wrong','n']],'false,null sites',*[sum(v[k] for v in null) for k in ['wrong','n']],'reach',min((v['reach'] for v in live),default=None))
if __name__=='__main__':analyze()
