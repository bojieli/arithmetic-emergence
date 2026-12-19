from score import *
s=np.load('alt.npz')
z=s['media'][0,7]
sc=s['scenarios'][24:32]
data=np.load('alt/0_main.npy')[7,:,:,0,16:]
ref=data[24:32];det=fit(data[:24])
parity=lambda y:np.mean(y*Y[None,:,None],axis=1)
hz=1/np.mean(1/z,axis=0)
c0=.8561834322235323
models=[z,np.stack([hz]*2),np.full_like(z,c0*c0)]
X=[]
for subset in [sc[:4],sc[4:]]:
    X.append(execute('./pilot',np.stack(models),subset,inv=10,rate=50)[:,:,:,0,16:])
x=np.concatenate(X,axis=1)
for label,y in zip(['original','coarse2','harmonic','neutral'],[ref,*x]):
    print(label,'rms',np.mean((y-ref)**2)**.5,'rel parity',np.linalg.norm(parity(y-ref))/np.linalg.norm(parity(ref)),'score',test(y,det).mean(),'per launch',np.round(test(y,det),4))
np.save('ablate.npy',x)
