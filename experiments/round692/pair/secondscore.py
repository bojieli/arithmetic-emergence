from growth import *
if Path('alt0.001.raw').exists():
    f,g=[np.fromfile(f'alt{q}.raw','d').reshape(-1,14) for q in [.001,-.001]]
    a=(f[:,2]+1j*f[:,3]+g[:,2]+1j*g[:,3])/2
    z=(f[:,0]-1j*f[:,1]-g[:,0]+1j*g[:,1])/2
    R,S=((f[:,12:]-g[:,12:])/2).T
    np.savez_compressed('second.npz',a=a,z=z,R=R,S=S)
else:
    d=np.load('second.npz');a,z,R,S=[d[k] for k in 'azRS']
t=np.arange(len(a))*2
assert len(t)==200001
out=[]
for start in range(40000,400000,20000):
 m=(t>=start)&(t<start+20000)
 u=t[m]
 w,A=fit(u,a[m],.40674,.0005)
 v,B=fit(u,z[m],.604,.0005)
 nu=2*w-v
 xx=np.hanning(len(u))*np.exp(-1j*(u-u[0])*nu)*2/len(u)
 rr,ss=xx@R[m],xx@S[m]
 out.append([start+10000,w,v,nu,abs(A),abs(B),abs(rr),abs(ss),np.angle(rr/ss)])
M=np.array(out)
np.savetxt('secondtable.txt',M)
print(M.mean(axis=0))
for j in (5,6):
    p=np.polyfit(M[:,0],np.log(M[:,j]),1)
    print(j,p[0]*1e6,'scatter',np.std(np.log(M[:,j])-np.polyval(p,M[:,0])))
