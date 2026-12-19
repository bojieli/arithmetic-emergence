from finite import *
def exact_tangent(k):
    g=.32
    L,_,T=m.symbols(k*step,n)
    a=1+.04*m.f(1)[0]
    M=[1.,0.,0.,1.]
    D=[0.]*4
    for f,chi in zip(m.f(1),(1,a,a,1)):
        u=2+.04*(f-L)
        du=.08*g*chi*L*T*T
        x,y,w,z=M;dx,dy,dw,dz=D
        M=[u*x-w,u*y-z,x,y]
        D=[u*dx+du*x-dw,u*dy+du*y-dz,dx,dy]
    t=m.eig(k*step,n,1)[0]
    deriv=-(D[0]+D[3])/(2*math.sin(t))
    calc=.16*g*L*T*T*weight([(k,1,0,0,0)])*M[1]/math.sin(t)
    return dict(k=k,trace=deriv,action=calc,relative=abs(calc/deriv-1))
z=[exact_tangent(k+d) for start in (128,1920) for k in tones(start) for d in (0,4)]
print(len(z),max(v['relative'] for v in z))
json.dump(z,open('sensitivity.json','w'),indent=1)
