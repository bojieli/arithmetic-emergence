"""Axial positive-frequency clock approximation in a prescribed ballistic pulse."""
import math,json,cmath
def run(g,dir,amp):
    n=400;h=.1;L=n*h;c2=1.209;mass2=.289;dt=.05
    x=[(j-n//2)*h for j in range(n)]
    p=[j*math.tau/L for j in range(-8,9)]
    w=[math.sqrt(mass2+4*c2*(math.sin(k*h/2)/h)**2)for k in p]
    def initial(t):
        return [sum(math.exp(-.5*(k/.45)**2)*cmath.exp(1j*(k*s-omega*(t-14.35)))for k,omega in zip(p,w)) for s in x]
    a,b=initial(-dt),initial(0.)
    out=[]
    for it in range(441):
        t=it*dt
        if it%20==0:
            q=[(z.conjugate()*u).imag for z,u in zip(b,a)]
            out.append([t,cmath.phase(sum(i*cmath.exp(1j*y*math.tau/L)for i,y in zip(q,x)))*L/math.tau,cmath.phase(b[n//2])])
        def local(y):
            s=amp*math.exp(-.5*((y-dir*(t-8.4))/1.4)**2)
            return mass2*(1-2*g*s/math.hypot(1,s))
        a,b=b,[2*z-a[j]+dt**2*(c2*(b[j-1]-2*z+b[(j+1)%n])/h**2-local(y)*z)for j,(z,y)in enumerate(zip(b,x))]
    return out
if __name__=='__main__':
    out={}
    for g in (.032,.30):
        for amp,d in ((0,1),(.5,1),(.5,-1),(1.,1)):
            r=out[f'{g}_{amp}_{d}']=run(g,d,amp)
            print(g,amp,d,r[10][1],r[18][1],(r[18][1]-r[10][1])/8.)
    open('pilot.json','w').write(json.dumps(out))
