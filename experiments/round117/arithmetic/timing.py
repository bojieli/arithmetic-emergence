from run import *
def sets():
 for p,n,d,e in [(9,80,2,12),(5,12,0,10)]:
  jobs=[]
  for eps in [.125,.03125]+([0,1/128,1/512,1/2048,1/8192] if p==9 else []):
   if eps in [.125,.03125]:
    pairs=[(a,b) for a in range(-1,p) for b in range(-1,p)]
    t=6
   else:
    pairs=[(a,b) for a in [1,2] for b in range(5)]+[(-1,1),(1,-1)]
    t=16
   jobs.extend((a,b,e,t,eps) for a,b in pairs)
  yield (p,n,1,d),jobs
def fresh():
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/sim'
  cpp=t+'/time.cpp'
  Path(cpp).write_text(Path('sim.cpp').read_text().replace('gap==10?40:20','40'))
  subprocess.run(['c++','-std=c++17','-O3',cpp,'-o',exe],check=True)
  raw=array('d')
  for g,jobs in sets():
   data=' '.join(map(str,(*g,len(jobs))))+'\n'+''.join(' '.join(map(str,j))+'\n' for j in jobs)
   raw.frombytes(subprocess.check_output([exe],input=data.encode()))
   print(g,len(jobs),len(raw),flush=True)
  if sys.byteorder!='little':raw.byteswap()
  Path('timing.bin').write_bytes(raw.tobytes())
def score():
 from collections import Counter
 raw=array('d',Path('timing.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0;rows=[]
 for g,jobs in sets():
  p,n,q,d=g
  for a,b,e,t,eps in jobs:
   v=raw[ix:ix+n*(t+1)]
   z=[harmonic(v[u*n:(u+1)*n],p,n,True) for u in range(t+1)]
   ix+=n*(t+1)
   target=None if min(a,b)<0 else q*a*b%p
   rows.append(dict(g=g,a=a,b=b,e=e,t=t,eps=eps,target=target,z=z,o=classify(g,z,1),d=classify(g,z,2)))
  for eps in sorted({j[-1] for j in jobs},reverse=True):
   group=[r for r in rows if r['g']==g and r['eps']==eps]
   for key in ['o','d']:
    results=Counter(('omit' if r['target']==None else ('correct' if r['target']==r[key][1] else 'failed'),r[key][0]) for r in group)
    print(p,eps,key,results)
 assert ix==len(raw)
 Path('timing.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
if __name__=='__main__':
 if '--fresh' in sys.argv:fresh()
 score()
