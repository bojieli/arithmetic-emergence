from pathlib import Path
import itertools
s=Path('calc.py').read_text().split("if __name__")[0]
s=s.replace('def packet(f,N,S,sign):','def packet(f,N,S,sign,k):').replace(' k=(1-sign)//2','').replace('name,N,S,T=args','name,N,S,T,ka,kb=args').replace('packet(f,N,S,j)','packet(f,N,S,j,ka if j==1 else kb)').replace('out/N,k,2','out/N,[2*ka,ka+kb,2*kb][k],2')
exec(s)
def task(args):
 r=calc(args)
 return [*args,r[4],r[5],r[6],r[6]-r[5],r[11]+r[21]]
if __name__=='__main__':
 fs=['0'+''.join(v) for v in itertools.permutations('1234')]
 jobs=[(f,2640,S,160,0,1) for f in fs for S in [80,160]]
 jobs+=[(f,2640,160,160,c,d) for f in ['01234','01324'] for c in range(5) for d in range(5) if c!=d and (c,d)!=(0,1)]
 with ProcessPoolExecutor(12) as pool:
  for r in pool.map(task,jobs):print(*r,flush=True)
