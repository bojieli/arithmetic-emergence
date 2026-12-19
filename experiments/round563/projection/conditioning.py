from estimate import *
for key in ('variance','intensity','raw'):
    c=Scalar(*inputs('../compact/cal.npz',key,6))
    lo,hi=(-.78,-.56) if key=='raw' else (-.5,-.25)
    print(key)
    for label,t,t2 in [('u',c.A,c.B),('v',c.U,c.V)]:
        n=len(t)
        w=np.hanning(n)[:,None]
        F=np.fft.fftfreq(n)*2*np.pi
        out=np.fft.fft(t*w,axis=0)
        out[(F<=lo)|(F>=hi)]=0
        adj=n*w*np.fft.ifft(out,axis=0)/np.sum(abs(out)**2)
        print('band noise gain',label,np.linalg.norm(adj))
        for i,diff in [(1,0),(2,0),(2,1),(4,1),(8,1),(16,1)]:
            t0=np.stack([t,t2],axis=-1)[:i]
            A=np.diff(t0,n=diff,axis=0).reshape(-1,2)
            sv=np.linalg.svd(A,compute_uv=False)
            J=np.linalg.pinv(A)@np.kron(np.diff(np.eye(i),n=diff,axis=0),np.eye(2))
            print(label,i,diff,'sv',*sv,'rms gain',np.linalg.norm(J))
