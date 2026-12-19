from design import *
def transverse(k):
    v=[1.+0j]*5
    for _ in range(200):
        z=[(4+2*cos(tau*i/5))*v[i]+cmath.exp(1j*h*k)*v[(i+1)%5]+cmath.exp(-1j*h*k)*v[(i-1)%5] for i in range(5)]
        norm=sqrt(sum(abs(t)**2 for t in z))
        v=[t/norm for t in z]
    return K*(8-norm)+4*sin(k/2)**2

def job(top,q,width,amplitude,m=360,n=800,steps=400):
    d=design(1,q)
    def eigen(x,y=0):
        l=transverse(y)+lam(h*x)
        return C-l if top else l
    x=q/h
    def omega(z,p=0):return angle(eigen(z,p))/.8
    t=.001
    v=(omega(x+t)-omega(x-t))/(2*t)
    k=eigen(x)
    beta=previous(k).conjugate()
    z=(omega(x+t)+omega(x-t)-2*omega(x))/t**2
    y=(omega(x,t)+omega(x,-t)-2*omega(x))/t**2
    d.update(amp=amplitude,m=m,n=n,steps=steps,width=width,speed=v,frequency=omega(x),moving=omega(x)-x*v,
        previous=[beta.real,beta.imag],r=-1 if top else 1,top=top,eigen=k,curvature=[y,z],
        predicted=[sqrt(1+(v*h*steps/width**2)**2) for v in (y,z)])
    return d

def jobs():
    return [job(top,q,width,amp) for top,q,width in [(False,.16,7.5),(True,.16,4.5),(True,0,4.5)] for amp in [.2,2,10,25,50,80,120,160]]

if __name__=='__main__':
    j=jobs()
    Path('cases.json').write_text(json.dumps(j,indent=1)+'\n')
    for x in j[::8]: print(x['speed'],x['curvature'],x['predicted'])
