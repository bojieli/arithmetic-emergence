from nuisance import adaptive
from infer import *
def sparse(m,x):
    for tag,M in subsets.items():
        t,D,g,margin=profile(m,x,M)
        j={'three':4,'pair':1,'axial':3,'single':1,'center':1}[tag]
        v=m.inputs(m.context(x,M,t,j),D,g,1)
        if tag=='single':
            yield 'singlePlain',(D,*v,400+t,g,margin)
            v=adaptive(m,x,M,t,D,g,0,1)
        if tag=='center':
            # Collapse the fitted pair to its mean to report a symmetric representative.
            l,r,b,y=v
            u=(l+r)/2
            c=m.weights(D)@m.F
            y=c@even(u,0j)[:5]
            v=(u,u,y-c[0],y)
        yield tag,(D,*v,400+t,g,margin)
        if tag=='three':
            for j in (1,2,3):
                yield f'three{j}',(D,*m.inputs(m.context(x,M,t,j),D,g,1),400+t,g,margin)
        if tag=='axial':
            for order,diff in [(0,2),(3,2)]:
                yield f'axial{order}',(D,*adaptive(m,x,M,t,D,g,order,diff),400+t,g,margin)
