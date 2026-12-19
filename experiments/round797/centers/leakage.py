from compare import *
for root in [789,790]:
 for f in sorted(Path(f'../../round{root}/volume').glob('*_pair*_.04_760_*.txt')):
    law,job,h,T,dr=f.stem.split('_')
    D=int(job[4:])
    v=np.loadtxt(f).reshape(761,2,3,10)
    for j,R in enumerate([32,40,44]):
        for lo in [560,600]:
            row=[]
            for k in [3,6]:
                z=v[:,:,j,k];power=v[:,:,j,k+1]
                sl=slice(lo,761)
                u=np.linspace(-1,1,761-lo)
                # use near-identity low-pass projection with Legendre drift, jointly null harmonics
                P=np.polynomial.legendre.legvander(u,2)
                A=np.polynomial.legendre.legvander(u,4)
                X=np.column_stack([P]+[A*trig(.814*m*t[sl,None]) for m in range(1,3) for trig in [np.cos,np.sin]])
                inv=np.linalg.pinv(X)[:3]
                weights=inv[2]
                def get(g):
                    return np.linalg.solve(inv@(P*g[:,None]),inv)
                # acceleration of fitted center = weighted sum with slowly varying power
                y=z[:,0]-z[:,1]
                gauge=2*c**3*Q/(D-y)**2
                integ=lambda x:np.cumsum(x)-.5*(x+x[0])
                f=integ(integ(gauge))[sl]
                op=[get(p)[2]*p for p in power[sl].T]
                def rel(w):return (w[0]@z[sl,0]-w[1]@z[sl,1])/((w[0]+w[1])@f*.5)
                row.extend([rel((weights,weights)),rel(op)])
            print(law,D,dr,R,lo,*row,'diff from both %',*[100*(row[i]/row[2]-1)for i in [0,1,3]])
