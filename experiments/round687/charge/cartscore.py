import numpy as np,sys
def report(path):
 d=np.loadtxt(path,ndmin=2)
 print(path,'columns',d.shape[1],'non-positive volume max',d[:,19].max())
 for a,b in [(0,50),(50,150),(150,300),(300,1000),(1000,1500),(1500,2500),(30000,40000),(d[0,0],d[-1,0])]:
    x=d[(d[:,0]>=a)&(d[:,0]<=b)]
    if len(x)<2 or x[-1,0]!=b: continue
    t=x[:,0]
    E,S,D,H,P,Q,J,A,U,L,neg,rr=x[:,9:].T
    avg=lambda z:np.trapezoid(z,x=t)/(b-a)
    end=lambda z:(z[-1]-z[0])/(b-a)
    print('t',a,b,'means E S Q A',*[round(avg(z),7) for z in (E,S,Q,A)],'rel residual src Gauss GaussLap flux',*[round(z/avg(E),8) for z in (avg(S+H-E)+end(D),avg(Q-S)-end(P),avg(L-S)-end(P),np.trapezoid(J,x=t)+E[-1]-E[0])])
if __name__=='__main__':
 for path in sys.argv[1:] or ['cartesian.txt','cartdt.txt']:report(path)
