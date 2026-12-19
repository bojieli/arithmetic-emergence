import math,cmath
pi=math.pi
K0=.20890894205034952
def f(on):
    a=(.2*math.log(84.79318771573914)-.8)*on
    b=-a/(1+.04*a)
    return a,b,b,a
dim=2
def symbols(q,n):
    K=K0/n**2
    L=lambda j:4*dim*math.sin(q*j/2)**2
    l=K*L(1)+(1+K0-K)*L(5)
    return l, K*(.8*L(1)+.2*L(4)),1-l/(12*(1+K0))
def transfer(q,n,on):
    a,b,c,d=1.,0.,0.,1.
    l=symbols(q,n)[0]
    for fj in f(on):
        r=2+.04*(fj-l)
        a,b,c,d=r*a-c,r*b-d,a,b
    return a,b,c,d
def eig(q,n,on):
    a,b,c,d=transfer(q,n,on)
    theta=math.acos((a+d)/2)
    p=(cmath.exp(-1j*theta)-a)/b
    v=p,1.
    x=[]
    for fj in f(on):
        x.append(v[1])
        v=v[1],(2+.04*(fj-symbols(q,n)[0]))*v[1]-v[0]
    return theta,p,x
def resonance(n,on):
    a,b=(.24,2*pi/15) if dim==2 else (.2,.285)
    for j in range(70):
        q=(a+b)/2
        if 2*eig(q,n,on)[0]+eig(-2*q,n,on)[0]>2*pi:b=q
        else:a=q
    return q
def predict(q,n,on,gamma,blend):
    t,p,x=eig(q,n,on)
    u,r,y=eig(-2*q,n,on)
    D=symbols(q,n); E=symbols(-2*q,n)
    V=-gamma*D[2]**2*E[2]*(D[blend]+E[blend]/2)
    S=sum(a*a*b for a,b in zip(x,y))
    return 2*t+u-2*pi,S,V,1j*(2*t+u)/4*n*n*V*S
if __name__=='__main__':
    for n in [2,4,8,16]:
        for on in [1,0]:
            q=resonance(n,on)
            print(n,on,q,math.cos(q),eig(q,n,on)[0],eig(-2*q,n,on)[0],predict(q,n,on,.032,0))
