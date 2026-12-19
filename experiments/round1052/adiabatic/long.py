from normalize import *
for q in sys.argv[1:]:
    f=matrix(q)
    for n,eta,count in [(51200,.0001625,36),(204800,.000040625,36)]:
        a=[]
        for i in range(count+1):
            om=2*np.pi*i/n+1j*eta
            x=f(om)
            print(q,n,eta,i,*np.stack([x.real,x.imag],1).ravel(),flush=True)
            a.append(x)
        np.savez(f'norm_{q}_{n}.npz',fr=a,n=n,eta=eta)
