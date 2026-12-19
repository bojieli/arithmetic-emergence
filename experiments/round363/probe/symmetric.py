from run import *
def odd():
 x=np.arange(5);U=np.roll(np.eye(5),-1,axis=0)
 e,V=np.linalg.eigh(np.diag(4-2*np.cos(2*np.pi*x/5))-U-U.T)
 v=V[:,4]-V[(-x)%5,4];v*=np.sign(v[1])
 t=v[:,None]*np.cos(2*np.pi*np.array([0,1,2,-2,-1])[None,:]/5)
 t/=np.mean(t*t)**.5
 assert np.max(abs(t[(-x)%5]+t))<1e-14
 return t
def runOdd(item):
 key,kw=item;c=config(**kw,s=(1,4));start=time.time();p=mode(*c['p'],True)
 eps=c.get('eps',0)
 s=(odd()+eps*mode(1,3,False))/np.sqrt(1+eps**2)
 raw=sp.check_output([('./triple' if key.startswith('ZT')else './grid'),*map(str,list(c.values())[:7])],input=s.tobytes()+p.tobytes())
 r=np.frombuffer(raw,dtype=float)
 np.savez_compressed(key+'.npz',trace=r[:-4].reshape(-1,15),info=r[-4:],src=s,probe=p,setup=json.dumps(c))
 print(key,round(time.time()-start,2),*r[-4:],flush=True)
cases=dict(Z={},Zminus=dict(A=-.01),Zquarter=dict(A=.0025),Zhalf=dict(A=.005),Zdouble=dict(A=.02),Zsource=dict(B=0),Zfree=dict(law=0),Zband=dict(p=(1,2)),Zlarge=dict(X=100,W=144),Zfine=dict(h=.0625),ZT={},ZTfine=dict(h=.0625),Z1=dict(A=.0025,eps=.01),Z10=dict(A=.0025,eps=.1),Z50=dict(A=.0025,eps=.5))
if __name__=='__main__':
 with cf.ThreadPoolExecutor(max_workers=9)as pool:list(pool.map(runOdd,cases.items()))
