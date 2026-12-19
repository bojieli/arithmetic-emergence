from run import *
def groups():
 for q in [1,-1,0]:
  jobs=[]
  for d,N in ([(64,50),(128,100),(256,200),(64,100),(16,200)] if q==1 else [(64,50)]):
   for c in [1,CSTAR]:
    for a in range(-1,5):
     for b in range(-1,5):
      jobs.append((a,b,d,.001,N,c,8*d,0))
      if q==1 and d==64 and N==50 and min(a,b)>=0:jobs.append((a,b,d,0,N,c,8*d,0))
  yield (0,q),jobs
def fresh():
 s=Path('tile.cpp').read_text()
 before='double bv=y%5==2&&c>=0?cos(tau*((c*z+n)%5)/5):0;'
 after='int j=c?(3*c)%5:1,l=c?(3*c)%5:4; double bv=y%5==2&&c>=0?.5*(cos(tau*((j*z+n)%5)/5)+cos(tau*((l*z+2*n)%5)/5)):0;'
 assert s.count(before)==1
 raw=array('d')
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/run'
  Path(t+'/split.cpp').write_text(s.replace(before,after))
  subprocess.run(['c++','-O3','-std=c++17',t+'/split.cpp','-o',exe],check=True)
  for group,jobs in groups():raw.extend(execute(exe,group,jobs))
 if sys.byteorder!='little':raw.byteswap()
 Path('split.bin').write_bytes(raw.tobytes())
def split():
 raw=array('d',Path('split.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 out=[];ix=0
 for (big,q),jobs in groups():
  for a,b,d,g,N,c,t,check in jobs:
   target=None if min(a,b)<0 or not g else q*a*b%5
   for T in (.2,.4,.8,1.6):
    peak=raw[ix]
    v=raw[ix+1:ix+26];ix+=26
    x,y,z=[coeff(v,1,l) for l in [0,1,2]]
    prod=y*z*(x.conjugate()**2)
    e=None if target==None else abs(cmath.phase(prod**2*cmath.exp(-8j*pi*target/5)))
    def dec(th):
     if min(abs(x),abs(y),abs(z))<=th:return None
     return round(cmath.phase(prod)*5/pi)*pow(4,-1,5)%5
    out.append(dict(q=q,a=a,b=b,d=d,N=N,L=N/d,c=c,g=g,T=T,peak=peak,target=target,x=x,y=y,z=z,phase_error=e,
       low=dec(1e-12),high=dec(1e-10),plow=dec(d*1e-12),phigh=dec(d*1e-10)))
 assert ix==len(raw)
 return out
if __name__=='__main__':
 if '--fresh' in sys.argv:fresh()
 rows=split()
 print('peak',max(r['peak'] for r in rows))
 main=[r for r in rows if r['T']==.8]
 omit=[r for r in main if r['target']==None]
 print('omit',len(omit),sum(r['low']!=None for r in omit))
 for q,d,N,c in sorted({(r['q'],r['d'],r['N'],r['c']) for r in main}):
  v=[r for r in main if (r['q'],r['d'],r['N'],r['c'])==(q,d,N,c) and r['target']!=None]
  print(q,d,N,c,*[sum(r[k]==r['target'] for r in v) for k in ['low','high','plow','phigh']],'min',min(abs(r[k]) for r in v for k in ['x','y','z']),'maxerr',max(r['phase_error'] for r in v))
 Path('split.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
