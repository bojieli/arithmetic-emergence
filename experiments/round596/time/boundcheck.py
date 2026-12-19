from compare import obs
from bound import *
if __name__=='__main__':
 c=Fit()
 anchors=[260,270,280,290]
 out=[]
 for k,(x,t,D,L,R,g) in enumerate(obs()):
    y=x[:,1].ravel()
    M=np.einsum('i,ijklm->jklm',c.weights(D),c.raw[:,t:t+361,1:]).reshape(-1,15)
    v=(R-L)/2;u=(R+L)/2
    x0=g*M@c.feat([u.real,u.imag,v.real,v.imag])
    rms=lambda z:np.linalg.norm(z)/len(z)**.5
    for dt in [-16,16]:
        if not 0<=t+dt<=120:continue
        def separation(d):
            B=np.einsum('i,ijklm->jklm',c.weights(d),c.raw[:,t+dt:t+dt+361,1:]).reshape(-1,15)
            return pair(M,B)
        grid=np.arange(250,306.)
        vals=np.array([separation(d) for d in grid])
        lo=grid[max(0,vals.argmin()-1)]
        hi=grid[min(len(grid)-1,vals.argmin()+1)]
        ans=minimize_scalar(separation,bounds=(lo,hi),method='bounded')
        out.append([k,D,t,dt,ans.x,rms(y-x0),ans.fun/2])
 for v in out:print(*v)
