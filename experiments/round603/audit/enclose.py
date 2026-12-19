from certify import levels,projector,T,D,a
A=levels[1]
f=lambda z:(2*A+z)/(z-4*A)
S=sum(f(z)*sum(y*y*x for x,y in zip(projector(i),a))/125 for i,z in enumerate(levels))
theta=(T-20)/50
phi=(S-10*f(levels[0])-T*f(levels[2]))/(20*f(levels[6]))
for label,x in [('S',S),('cos theta',theta),('cos phi',phi)]:
    print(label,x.l*10**8//D,-(-x.h*10**8//D),'units of 1e-8')
assert 0<theta.l<theta.h<D and 0<phi.l<phi.h<D
