from run import *
def test():
    tab=np.load('../../round1006/screenreturn/walk.npz')
    h=.04
    half=int(np.ceil((1.45*960+178)/h))+4
    v=tab['v'][67500-half:67500+half+1]
    B=tab['T'][v]
    x=np.load('../../round1006/screenreturn/screened_0.04_960.npy')
    P=h*h*np.mean(x*(4*x-sum(x[:,k] for k in tab['ids'][:,1:].T)))/8
    K=np.mean(B*(1+np.roll(x,-1,axis=0)-x)**2)+P
    print('R1006 cached',np.sqrt(K),P,P/K)
    z=subprocess.check_output(['./solver',str(len(v)),'.04'],input=tab['ids'].astype('i').tobytes()+B.T.tobytes())
    _,_,fl,b,q,r,d=map(float,z.split())
    print('recomputed',np.sqrt(b+q),q,q/(b+q),r,d)
    assert abs(P-q)<1.e-10 and abs(K-b-q)<1.e-10
    a=np.loadtxt('969.log',skiprows=1)
    u=np.log(a[0,3]/a[2,3])/np.log(a[0,1]/a[2,1])
    print('R969 symmetric log derivative',u,'vs energy',a[1,4])
    assert abs(u-a[1,4])<1.e-8
    for k,(_,h) in cases.items():
        a=np.loadtxt(str(k)+'.log',skiprows=1)
        v,alpha=a[a[:,1]==h][0,3:5]
        K=v*v
        print(k,'phase speed,alpha at 45 degrees',np.sqrt(.5*(K+c*c)),alpha*K/(K+c*c),'ray',np.sqrt(2*K*c*c/(K+c*c)),alpha*c*c/(K+c*c))
    print('asymptotic target',20.196035706290914/.50803849463811)
test()
