from check import *
def probe(w,N=4,n=1,cut=None):
 d=np.load(f'../../round466/native/fine_{w}_{N}.npz')
 r=d['r'];X=d['X'];h=.25/n
 sp=CubicSpline(np.r_[-r[1::-1],r],np.concatenate([X[1::-1],X]))
 r=(np.arange(len(r)*n)+.5)*h
 Z=sp(r)
 if cut: Z[:,:,2:]*=np.cos(.5*np.pi*np.clip((r-cut)/80,0,1))[:,None,None]**2
 _,FF=kernel(Z,N)
 f=FF[0].mean(axis=1).real
 q=4*np.pi*r*r*h
 vals=[]
 for k in range(5,3*N+1,5):
    z=FF[k].mean(axis=1)
    b=abs(q@z)
    light=abs(q@(z*np.sinc(k*w*r/np.pi)))
    c=abs((r*h*np.cos(k*w*r))@z)
    # sinc x >=1-x^2/6 ; L2 version
    shape=abs((q*r*r)@f)
    lower=np.sqrt(6*b/(q@f))/(k*w)
    # ratio cut tail and first sign test
    vals.extend([k,b,light,c,lower,np.sqrt(shape/(q@f))])
 return vals
if __name__=='__main__':
 for w in [.394591845,.407,.4089,.412,.414]:
    for N,n,cut in [(2,1,None),(3,1,None),(4,1,None),(4,4,None),(4,4,200)]:
        print(w,N,n,cut,*probe(w,N,n,cut))
