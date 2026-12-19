from analyze import *
dt=.05
def response(f,m,u,on):
    # Harmonic e^-ift. Second difference exterior with damped leapfrog, Neumann outer.
    O=(2*np.sin(f*dt/2)/dt)**2
    S=np.sin(f*dt)/dt
    eta=1.
    for r in range(on+400,400,-1):
        eta=1/(2-O+m*m*(1+u/r)**2-2j*S*.25*(max(0.,(r-on)/400)**3)-eta)
    return S*np.imag(eta)
def analyze(s,e,save=False):
    a=np.memmap('fine.raw',mode='r',dtype='f',shape=(e//2,125,3,3))[s//2:e//2]
    n=len(a)
    f=2*np.pi*np.fft.fftfreq(n,2)
    w=np.hanning(n);w/=np.sqrt((w*w).mean())
    means=np.einsum('t,tcr->r',w*w,a[:,:,:,0])/(125*n)
    print('window',s,e,'means_u',means)
    def trans(z,m,r,k):
        l,Q=np.linalg.eigh(block('n',z))
        U=(np.repeat(Q,5,axis=0)*np.exp(2j*np.pi*z*np.arange(125)[:,None]/5)/np.sqrt(5)).conj()
        c=U[:,abs(np.sqrt(abs(l))-m)<1e-5]
        return ifft((a[:,:,r,k]@c)*w[:,None],axis=0)
    def power(z,m,r):
        return -const*(2 if z else 1)*(trans(z,m,r,1).conj()*trans(z,m,r,2)).sum(1).real
    def amp(z,m,r):
        return const*(2 if z else 1)*(abs(trans(z,m,r,0))**2).sum(1)
    m=np.sqrt(np.linalg.eigvalsh(block('n',1))[15])
    assert abs(m-.81765)<1e-5
    cut=2*np.arcsin(m*dt/2)/dt
    loc=2*np.arcsin(m*(1+means[2]/400)*dt/2)/dt
    print('threshold',cut,loc)
    core=amp(2,.415627,0)
    f1=f[core.argmax()]
    print('carrier',f1,'twice',2*f1,'second',-f[amp(1,m,0).argmax()])
    for r in (1,2):
        P=power(1,m,r)
        B=power(1,.359436,r)
        C=power(2,.415627,r)
        total=-const*np.einsum('t,tc,tc',w*w,a[:,:,r,1],a[:,:,r,2])/n
        print('r', [10,150,400][r],'total main2 subvac sublocal near2(±.00025) R692 main1 peak2')
        print(total,P.sum(),P[abs(f)<cut].sum(),P[abs(f)<loc].sum(),P[abs(f+2*f1)<.00025].sum(),B[abs(abs(f)-.407)<.02].sum(),C.sum(),-f[P.argmax()])
    i=abs(f+.817)<.016
    F=f[i]
    Us=amp(1,m,2)[i]
    observed=P[i]
    pp=np.array([response(F,m,u,on)*Us for u,on in [(means[2],400),(0.,400),(means[2],1200),(means[2],3200)]])
    print('exterior observed measured_mean vacuum onset1200 onset3200')
    for j in [abs(F)>0,abs(F)<cut,abs(F)>=cut]:
        print(observed[j].sum(),*pp[:,j].sum(axis=1))
    if save:
        np.savetxt('exterior.txt',np.column_stack((-F,Us,observed,pp.T)),fmt='%.10g',header='|frequency| amplitude_squared observed measured_mean vacuum onset1200 onset3200')
if __name__=='__main__':
    d=np.loadtxt('../../round669/rotation/npair_1e-05_.05.txt')
    seen=np.loadtxt('fine.txt')
    print("max_abs_E150_discrepancy",np.max(np.abs(seen[::250,6]-d[:201,7]*4*np.pi)))
    for t in range(10000,100001,10000):
        print('E150',t,seen[t//2,6],d[t//500,7]*4*np.pi)
    for s,e in [(50000,100000),(30000,60000),(70000,100000)]:
        analyze(s,e,s==50000)
