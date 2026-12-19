from test import *
from bound import upper
def stats():
    for e in [.008,.004]:
        for dt in [None,.0625,.04]:
            for w in [21,45,65]:
                D=np.array([test(q,e,j,dt,w)for q in 'lmp'for j in [0,1,2]])
                print('e dt width',e,dt,w,'max |q/k−p|,|k−1|,relative error on-shell,age',abs(D[:,0,6]).max(),abs(D[:,0,4]-1).max(),abs(D[:,2,5]/D[:,2,0]).max(),abs(D[:,2,5]).max())
    for dt in [None,.0625]:
        for q in 'lmp':
            z,s,r=test(q,dt=dt)
            p,_,M,B,K,end,A0=extract(q,1080,dt=dt)
            print('R970',dt,q,'p late, observed μtime, failures from qk, pconst, onshell',p,64*M,64*(B*z[3]+K*z[4]-M),64*(B*z[0]+K-M),64*(.5*(B*z[0]-end)-M))
            raw1=np.array([extract(q,T,dt=None) for T in [720,960]])
            adj=np.array([extract(q,T,dt=.0625) for T in [720,960]])
            for u,v in [(raw1,adj),(adj,raw1)]:
                a,k=np.linalg.solve(u[:,3:5],v[:,2])
                print('raw motion corrected age' if u is raw1 else 'corrected motion raw age','q k gap',a,k,a/k-u[0,0])
if __name__=='__main__':stats()
