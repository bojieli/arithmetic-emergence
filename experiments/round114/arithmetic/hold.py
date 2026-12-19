from run import *
def sets():
 for p,n,amps in [(15,80,[11,13]),(9,80,[9,10]),(9,80,[22,24,30,40,48]),(9,120,[22,24,30,40,48])]:
  cases=[(-1,-1),(-1,1),(1,-1),(0,0),(1,0),(p-1,0),(1,1),(4,2),(3,3),(1,3),(p-1,p-1)]
  yield (p,n,1),[(a,b,e,2) for e in amps for a,b in cases]
def generate():
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/sim'
  subprocess.run(['c++','-std=c++17','-O3','planes.cpp','-o',exe],check=True)
  ans=array('d')
  for (p,N,q),pairs in sets():
   data=f'{p} {N} {q} {len(pairs)}\n'+''.join(f'{a} {b} {e} {T}\n' for a,b,e,T in pairs)
   ans.frombytes(subprocess.check_output([exe],input=data.encode()))
   print(p,N,q,len(pairs),len(ans),flush=True)
  if sys.byteorder!='little':ans.byteswap()
  Path('hold.bin').write_bytes(ans.tobytes())
def classify_local(p,z,double=1):
 if min(map(abs,z))<=1e-10:return None
 a,b=z
 phi=13*cmath.phase(-a)-3*cmath.phase(-b)
 return round(double*phi*p/(2*pi))*pow(-32*double,-1,p)%p
def read():
 raw=array('d',Path('hold.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0;rows=[]
 for group,((p,n,q),jobs) in enumerate(sets()):
  for a,b,e,t in jobs:
   for sat in [0,1]:
    z=[harmonic(raw[ix+j*n:ix+(j+1)*n],p,n,j!=5) for j in range(6)]
    ix+=6*n
    total,plane,logterm=z[2:5]
    target=None if min(a,b)<0 else a*b%p
    skip=[x-y for x,y in zip(total,plane)]
    early=any(classify_local(p,s)!=None for s in z[:2])
    rows.append(dict(p=p,n=n,a=a,b=b,e=e,sat=sat,target=target,total=total,plane=plane,logterm=logterm,
     read=classify_local(p,total),doubled=classify_local(p,total,2),skip=classify_local(p,skip),early=early))
 assert ix==len(raw)
 return rows
def summarize(rows):
 assert not any(t['early'] for t in rows)
 for sat in [0,1]:
  for n in [80,120]:
   for amp in sorted({t['e'] for t in rows if t['n']==n}):
    g=[t for t in rows if t['sat']==sat and t['n']==n and t['e']==amp]
    live=[t for t in g if t['target']!=None]
    main=[t for t in live if t['b']]
    omit=[t for t in g if t['target']==None]
    def hits(g,key):return sum(t['target']==t[key] for t in g)
    print(sat,n,amp,'active',len(live),*[hits(live,key) for key in ('read','doubled')],'charged',*[hits(main,key) for key in ('read','doubled','skip')],'controls',hits(omit,'read'),
    'plane,log',*[max(abs(x) for t in main for x in t[key]) for key in ['plane','logterm']])
if __name__=='__main__':
 if '--fresh' in sys.argv:generate()
 out=read()
 summarize(out)
 Path('hold.json').write_text(json.dumps(out,default=lambda z:[z.real,z.imag],separators=(',',':'),allow_nan=False)+'\n')

