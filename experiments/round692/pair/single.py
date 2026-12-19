from growth import *
def proc(path):
    if Path(path).exists():
        d=np.fromfile(path,'d').reshape(-1,14)
        np.savez_compressed(path+'.npz',d=d[:,[0,1,2,3,12,13]])
    else:
        d=np.zeros((200001,14))
        d[:,[0,1,2,3,12,13]]=np.load(path+'.npz')['d']
    t=np.arange(len(d))*2
    a=d[:,2]+1j*d[:,3];z=d[:,0]-1j*d[:,1]
    R,S=d[:,12:].T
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
    np.savetxt(path+'.txt',M)
    print(path,M.mean(axis=0))
    for j in (5,6):
        p=np.polyfit(M[:,0],np.log(M[:,j]),1)
        print(j,p[0]*1e6,'scatter',np.std(np.log(M[:,j])-np.polyval(p,M[:,0])))
if __name__=='__main__':
    for path in ['alt0.001.raw','alt-0.001.raw']:proc(path)
