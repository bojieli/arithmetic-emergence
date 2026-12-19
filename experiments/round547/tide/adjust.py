s=open('solve.py').read().replace('M=5','M=9').replace('leggauss(4*(M-1)+1)','leggauss(2*M-1)').replace('ell=np.arange(M)*2','ell=np.arange(M)').replace('[len(x)//2:]','').replace('wg=wg.copy();wg[0]/=2','wg=wg*.5').replace('for i in range(1,M):wave[:,:,i]=moving.run_moving(r,t,D,2*i,2)','for i in range(1,M):wave[:,:,i]=moving.run_moving(r,t,D,i,2) if i%2==0 else 0').replace("str(scale),'5'","str(scale),'9'").replace('data=y[:,13:].reshape(1101,16,5)','''data=np.concatenate([y[:,13:18],y[:,18+2125:]],axis=1).reshape(1101,28,5)
    lines=y[:,18:18+2125].reshape(1101,85,5,5)
    ix=np.arange(-42,43)
    ext=extra[:,abs(ix),:,0]*np.where(ix[:,None]<0,(-1)**ell,1)[None,:,:,None,None]
    lines=lines+ext.sum(axis=2)''').replace('1101,3,5,5','1101,3,9,5').replace('return np.unwrap(np.angle(z)),s,','return np.unwrap(np.angle(z)),s,lines@ref,')
s=s[:s.index("if __name__==")]
open('run.py','w').write(s)
