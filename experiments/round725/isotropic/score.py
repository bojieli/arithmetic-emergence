from run import *
d=np.genfromtxt('data.txt',dtype=None,names=True,encoding=None)
print('stiffness bounds',1/np.mean(1/b),np.mean(b))
print('max residual flux its',*[max(d[k]) for k in ['balance','flux','iterations']])
def array(d):
 return np.stack([d[name]for name in ['xx','xy','xz','yx','yy','yz','zx','zy','zz']],axis=-1).reshape(*d.shape,3,3)
def estimate(x):return (x.mean(),x.std(ddof=1)/np.sqrt(len(x)))
def vec(*x):return ' '.join('%.7g'%z for z in x)
for tag in ['walk','frozen','gated','binary']:
 print(tag,'n count trMean se speed se xMean se transverse se offRMS directionalSpread labelSpread diff(0−50) se')
 for n in [6,10,16,24,32]:
    q=d[(d['tag']==tag)&(d['n']==n)&np.isin(d['label'],[0,25,50,75,100])]
    K=len(np.unique(q['seed']))
    a=array(q).reshape(K,-1,3,3)
    diag=np.diagonal(a,axis1=-1,axis2=-2)
    off=a[...,np.array([0,0,1]),np.array([1,2,2])]
    avg=diag.mean(axis=-1)
    delta=avg[:,0]-avg[:,np.where(q['label']==50)[0][0]] if tag!='frozen' else diag[:,0,0]-diag[:,0,1:].mean(axis=-1)
    print(n,K,vec(*estimate(avg.mean(axis=1)),*estimate(avg.mean(axis=1)**.5),*estimate(diag[:,:,0].mean(axis=1)),*estimate(diag[:,:,1:].mean(axis=(1,2))),np.sqrt(np.mean(off**2)),np.ptp(np.sqrt(np.linalg.eigvalsh(a)),axis=-1).mean(),np.ptp(np.sqrt(avg),axis=1).mean(),*estimate(delta)))
for seed in [1000,1001]:
 a=array(d[(d['tag']=='walk')&(d['n']==10)&(d['seed']==seed)])
 v=np.sqrt(np.linalg.eigvalsh(a));tr=np.sqrt(np.trace(a,axis1=-1,axis2=-2)/3)
 print('all125',seed,len(a),tr.min(),tr.max(),v.min(),v.max(),np.sqrt(np.trace(a.mean(axis=0))/3))
