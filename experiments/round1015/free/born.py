from score import *
def born(r):
 h=.02 if r in [1014,985] else .04
 C=.715413873 if h==.02 else .718663485
 chi=np.load(str(r)+'chi.npy')
 n=len(chi)//2;N=min(n,int(np.ceil(C*720/h))+1)
 diff=np.diff(chi)
 f=diff[n:n+N]-diff[n-N:n][::-1]
 x=(np.arange(N)+.5)*h
 def grad(z):
    y=np.clip(.5+(abs(z)/c-300)/150,0,1)
    return -.004*30/150/c*y*y*(1-y)**2
 def calc(t):
    d=C*t
    j=np.searchsorted(x,d)
    z=2*x[:j]-d
    y=grad(d)*(1+c/C)+grad(z)*(1-c/C*np.sign(z))
    return -.25*h*np.dot(f[:j],y)
 z=np.array([calc(t0) for t0 in t])
 k=round(2/h)
 q=(8*(chi[n+k]-chi[n-k])-(chi[n+2*k]-chi[n-2*k]))*h/24
 print(r,'pred mean, fit, Age680',z[period].mean()*1e6,fit(age(z))*1e6,age(z)[680]*1e6,'impulse',.004*c/C*(1+c/C)*(1+q))
 if '--compare' in sys.argv:
    data=get(r)
    y=.5*(data[0,:,5].mean(1)-data[1,:,5].mean(1))
    rms=lambda x:1e6*np.mean(x*x)**.5
    print('measured',y[period].mean()*1e6,fit(age(y))*1e6,age(y)[680]*1e6,'rate RMS full,late and errors',rms(y),rms(y[period]),rms(y-z),rms((y-z)[period]))
if __name__=='__main__':
 for r in [1014,985,969,990]:
    if Path(str(r)+'chi.npy').exists():born(r)
