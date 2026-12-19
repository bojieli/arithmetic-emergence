from predict import *
def evaluate(r,K):
 code={1174:'phase',1182:'rate',1185:'rest',1187:'low'}[r]
 folder,tag=('light','axial') if K==1 else ('heavy','heavy')
 q=field(f'{r}/{folder}',tag,K)
 p=phase(q);base,F=init(K)
 y=F(p);usable=min(abs(q[2000:]))/abs(q[0])>.05 and min(np.diff(p))>0 and max(np.diff(p))<np.pi
 row=estimate_rates(K,'actual',p);row['usable']=usable
 print('actual',row)
 rows=[]
 for key in ['rest','reduced','phasevol','phasecurv','ratevol','ratecurv','lowvol','lowcurv']:
  a=surrogate(K,key)
  err=y-F(a);u=scan(tau+err,tau,1000)
  sq=0.
  for i in range(2000,8001-1119):
   j=i+1119;v=1e6*(err[j:]-err[i])/(tau[j:]-tau[i])
   sq+=v@v
  denom=np.sqrt(sq/u['n'])
  amp=abs(np.load(f'{K}-{key}.npy'))
  R=abs(q[2000:]);S=np.interp(tau[2000:],t,amp)
  rows.append(dict(round=r,K=K,usable=usable,model=key,worst=u['worst'],rms=denom,whole=(err[-1]-err[2000])/(tau[-1]-tau[2000])*1e6,phase_max=max(abs((p-a)[2000:])),amp_rms=np.linalg.norm(R-S)/np.linalg.norm(R),peak_obs=row['peak'],matched_obs=row['matched'],whole_obs=row['whole']))
  print(key,'rms',denom,'worst',u['worst'],'phase max',rows[-1]['phase_max'],'amp rms',rows[-1]['amp_rms'])
 write(f'score-{r}-{K}',rows)
if __name__=='__main__':evaluate(*map(int,sys.argv[1:]))
