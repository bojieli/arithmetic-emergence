from run import *
def monitor(trace,ratio):
 recent=[]
 for r in trace:
  if (not ratio or .35<=r['ratio']<=.82) and r['read']!=None and r['margin']<pi/10 and r['residual']<.001 and .0025<=r['k']<=.028:
   recent=(recent+[r])[-3:]
   if len(recent)==3 and len(set(z['read'] for z in recent))==1 and max(z['k'] for z in recent)<1.05*min(z['k'] for z in recent):
    return r
  else:recent=[]
def joint_case(sim,sensor,N,eps,mask=15):
 _,_,i,j,M,*extras=schedule(N)
 rows=[]
 T=4*M
 for p in range(5):
  seed=10000*N+400*round(eps*1000)+mask*10+p
  delay=(N//2+3*p)%8
  raw,nt=simulate(sim,N,i,j,M,p,eps,mask,delay,seed)
  for stride in [1,2]:
   content=array('d')
   for level in BIN:
    for site in range(11):
     w=N*site//11
     for t in range(nt):
      for r in range(-64,65):
       idx=2*(t*N+(w+stride*r)%N)
       content.append(raw[idx]+level*raw[idx+1])
   pack=array('d')
   tests=[]
   ix=0
   for noise in BIN:
    for site in range(11):
     start=(3*p+7*site)%(1+T//24)
     tests.append((noise,site,start))
     pack.extend([0.]*129)
     pack.extend(content[ix+129*start:ix+129*nt])
     ix+=129*nt
   preds=array('d',subprocess.check_output([sensor],input=pack.tobytes()))
   idx=0
   for noise,site,start in tests:
     single=[];pooled=[]
     for t in range(start,nt):
      for arr in (single,pooled):
       a=read(preds[idx:idx+5],2*pi*stride/N,delay+8*(t+1))
       a['ratio']=preds[idx+2]/max(1e-100,preds[idx+1])
       arr.append(a)
       idx+=5
     rows.append(dict(stride=stride,noise=noise,site=site,p=p,delay=delay,T=T,start=start,frame=chronological(single),
        pooled=monitor(pooled,False),balanced=monitor(pooled,True)))
   assert idx==len(preds)
 return dict(N=N,i=i,j=j,M=M,eps=eps,mask=mask,rows=rows)
def show(out):
 for stride in [1,2]:
  trial=[dict(rows=[r for r in d['rows'] if r['stride']==stride]) for d in out]
  for level in BIN:
   a=stats(trial,'balanced',level)
   a['late']=sum(1 for d in trial for r in d['rows'] if r['noise']==level and r['balanced'] and r['balanced']['t']>r['T'])
   print(stride,level,a,flush=True)
def main_joint():
 out=[]
 with tempfile.TemporaryDirectory() as tmp:
  sim=tmp+'/self'
  sensor=tmp+'/joint'
  for stem,exe in [('self',sim),('joint',sensor)]:
   subprocess.run(['c++','-O3','-std=c++17',stem+'.cpp','-o',exe],check=True)
  for u,N in enumerate([692,1094,1416,1744,2144,2398]):
   eps=.02
   out.append(joint_case(sim,sensor,N,eps))
   print(N,eps,stats(out[-1:],'balanced'),flush=True)
  show(out)
  for mask in [14,13,11,7]:
   out.append(joint_case(sim,sensor,1094,.02,mask))
   print('missing',mask,stats(out[-1:],'balanced'),flush=True)
  show(out[-4:])
 Path('spacing.json').write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')
if __name__=='__main__':main_joint()

