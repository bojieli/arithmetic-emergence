import glob,json,sys
import numpy as np
for p in sorted(glob.glob('runs/*.args.json')):
 a=json.load(open(p))
 assert a['rule']=='orig' and a['NY']==5 and a['pin']==1
 prefix=a['out']
 x=np.load(prefix+'.npy').reshape(-1,5,5,5)
 W=(x-1)@np.exp(4j*np.pi*np.arange(5)/5)
 t=np.arange(len(x))*2
 d=[json.loads(l) for l in open(prefix+'.light.jsonl') if l.endswith('\n')]
 if not d:continue
 g=[r for r in d if 'Ec50' in r]
 if not g:continue
 print(prefix,'t',d[-1]['t'],'clock',t[-1],'y rms %.3g -> %.3g E50/E0 %.5f -> %.5f'%(np.sqrt(d[0]['yvar']),np.sqrt(d[-1]['yvar']),g[0]['Ec50']/d[0]['E'],g[-1]['Ec50']/d[0]['E']))
 if t[-1]<=1000: continue
 for label,S in [('local0',W[:,0,0]),('local2',W[:,2,0]),('mean',W[:,:,0].mean(1)),('vector',W)]:
    S=S.reshape(len(t),-1)
    amp=np.linalg.norm(S,axis=1)
    z=(S[:-1].conj()*S[1:]).sum(1)
    ph=np.r_[0,np.cumsum(np.angle(z))]
    fit=np.polyfit(t[:500],ph[:500],1)
    err=ph-np.polyval(fit,t)
    print(' ',label,'ω %.8f minA %.5f worst forecast rad %.6f terminal %.6f maxstep %.4f'%(fit[0],amp.min()/amp[0],np.abs(err[500:]).max(),err[-1],np.abs(np.angle(z)).max()))
