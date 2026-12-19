from wind import *
from run import data,summarize
def check():
 cases=[(L,b,k) for L in (1,20) for b in range(5) for k in range(5 if L==1 else 1)]
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/test'
  subprocess.run(['c++','-O3','-std=c++17','independent.cpp','-o',exe],check=True)
  lines=iter(subprocess.check_output([exe],input=''.join(f'{l} {b} {k}\n' for l,b,k in cases).encode()).splitlines())
 samples={}
 for L,b,k in cases:
  for i in range(L):
   K,G,U=map(float,next(lines).split())
   samples[L,b,k+i]=dict(P=K+G-U,E=K+G+U)
 r1=summarize(data());r2=extract()
 out=[]
 for L in [1,20]:
  for b in range(5):
   ref=next(r for r in (r1 if L==1 else r2) if r['L']==L and r['a']==2 and r['b']==b and r['q']==1 and r['T']==.8 and r['g'] and r.get('n',32)==32 and not r.get('k',0))
   for field in ['E','P']:
    z=harmonic([samples[L,b,i][field] for i in range(5 if L==1 else L)])
    out.append(dict(L=L,b=b,field=field,Z=z,decoded=decode(z),distance=abs(z-ref['z'][field])))
    print(L,b,field,decode(z),abs(z-ref['z'][field]))
 return out
if __name__=='__main__':
 Path('check.json').write_text(json.dumps(check(),default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
