from modes import *
from array import array
BIN=(0,1e-13,1e-11,1e-10)
def simulate(exe,N,i,j,M,p,eps,mask,delay,seed):
 data=f'{N} 1 {2*M+2} {delay}\n{i} {j} 1 {p} 0 0 {mask} 0 {eps}\n'+launch(2*pi/N,i,j)+f'\n{seed}'
 raw=array('d',subprocess.check_output([exe],input=data.encode()))
 nt=len(raw)//(2*N)
 assert len(raw)==nt*2*N
 return raw,nt
def product(phi):return round(-5*phi/(2*pi))%5
def read(row,actual,time):
 k,x,y,phi,res=row
 ok=min(x,y)>1e-11
 cls=product(phi) if ok else None
 angle=abs(cmath.phase(cmath.exp(1j*(phi+2*pi*product(phi)/5))))
 return dict(t=time,k=k,err=k/actual-1,amp=min(x,y),phase=phi,margin=angle,residual=res,read=cls)
def chronological(rows):
 recent=[]
 for r in rows:
  if r['read']!=None and r['margin']<pi/10 and r['residual']<.001 and .0025<=r['k']<=.028:
   recent=(recent+[r])[-3:]
   if len(recent)==3 and len(set(z['read'] for z in recent))==1 and max(z['k'] for z in recent)<1.10*min(z['k'] for z in recent):
    return r
  else:recent=[]
def sensor_data(raw,N,nt):
 out=array('d')
 for level in BIN:
  for j in range(11):
   w=N*j//11
   for t in range(nt):
    sl=2*t*N
    for r in range(w-64,w+65):
     idx=sl+2*(r%N)
     out.append(raw[idx]+level*raw[idx+1])
 return out.tobytes()
def case(sim,sensor,N,eps,mask=15):
 _,_,i,j,M,*extras=schedule(N)
 rows=[]
 T=4*M
 for p in range(5):
  seed=10000*N+400*round(eps*1000)+mask*10+p
  delay=(N//2+3*p)%8
  raw,nt=simulate(sim,N,i,j,M,p,eps,mask,delay,seed)
  preds=array('d',subprocess.check_output([sensor],input=sensor_data(raw,N,nt)))
  assert len(preds)==4*11*nt*5
  idx=0
  for noise in BIN:
   for site in range(11):
    trace=[]
    for t in range(nt):
     trace.append(read(preds[idx:idx+5],2*pi/N,delay+8*(t+1)))
     idx+=5
    at=min(trace,key=lambda x:abs(x['t']-3.5-T))
    rows.append(dict(noise=noise,site=site,p=p,delay=delay,T=T,scheduled=at,causal=chronological(trace)))
 return dict(N=N,i=i,j=j,M=M,eps=eps,mask=mask,rows=rows)
def stats(cases,mode='causal',noise=0):
 rows=[row for d in cases for row in d['rows'] if row['noise']==noise]
 accepted=[row for row in rows if row[mode] and row[mode]['read']!=None]
 gain=[abs(row[mode]['err']) for row in accepted]
 return dict(total=len(rows),correct=sum(row['p']==row[mode]['read'] for row in accepted),
    active=len(accepted),k5=sum(g<=.05 for g in gain),worst=max(gain,default=None),
    joint=sum(row['p']==row[mode]['read'] and abs(row[mode]['err'])<=.05 for row in accepted),
    late=sum(row[mode]['t']>row['T'] for row in accepted) if mode!='scheduled' else 0)
def main():
 out=[]
 with tempfile.TemporaryDirectory() as tmp:
  sim=tmp+'/self'
  sensor=tmp+'/sensor'
  for stem,exe in [('self',sim),('sensor',sensor)]:
   subprocess.run(['c++','-O3','-std=c++17',stem+'.cpp','-o',exe],check=True)
  for u,N in enumerate([368,516,658,874,948,1128,1236,1456,1636,948,948]):
   eps=[.012,.020,.030][u%3] if u<9 else (.012 if u==9 else .030)
   out.append(case(sim,sensor,N,eps))
   print(N,eps,stats(out[-1:],'scheduled'),stats(out[-1:]),flush=True)
  for b in BIN:
   print('combined',b,stats(out,'scheduled',b),stats(out,'causal',b),flush=True)
  for m in [14,13,11,7]:
   out.append(case(sim,sensor,948,.020,m))
   print('missing',m,stats(out[-1:],'scheduled'),stats(out[-1:]),flush=True)
 Path('results.json').write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')
if __name__=='__main__':main()

