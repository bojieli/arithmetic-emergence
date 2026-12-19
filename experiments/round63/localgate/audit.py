"""Independent integer stencil and permutation audit on a small periodic box."""
import json
from pathlib import Path
from itertools import product
from routes import table
P=5;M=15;ctr=(14,0,6)
def dist(x):return sum(((u-c+M//2)%M-M//2)**2 for u,c in zip(x,ctr))
def advance(x,j,n):
    y=list(x);y[j]=(y[j]+n)%M
    return tuple(y)
def shift(x,j,n):
    u=[0]*3
    i,k=(j+1)%3,(j+2)%3
    u[i]=3*n*x[k]%P;u[k]=-3*n*x[i]%P
    return tuple(u)
def plus(z,w):return tuple((x+y)%P for x,y in zip(z,w))
def code(x):return (x[0]*M+x[1])*M+x[2]
def field(x,z):
    a=code(x);b=z[0]*25+z[1]*5+z[2]
    return (17*a+29*b+a*b)%53-26,(23*a-11*b+a*b*b)%47-23
def check_edges():
    # K scaled from .25 to 1. Compare sorted counts, net forces and quadratic forms as integers.
    radii=(2,4,6);d={r:dict(active=0,off=0,boundary=0,quadratic=0,bilinear=0,force=0) for r in radii}
    for x in product(range(M),repeat=3):
        for j in range(3):
            y=advance(x,j,1);delta=shift(x,j,1)
            assert plus(delta,shift(y,j,-1))==(0,0,0)
            q=b=zero=0
            for z in product(range(P),repeat=3):
                u,v=field(x,z);U,V=field(y,plus(z,delta))
                q+=(U-u)**2;b+=(U-u)*(V-v)
                zero+=u*(V-v)+U*(v-V)
            assert zero==-b
            for radius in radii:
                S=d[radius];A=dist(x)<=radius*radius;B=dist(y)<=radius*radius
                k=not (A and B)
                S['boundary']+=125*(A!=B);S['off']+=125*(not k)
                S['active']+=125*k;S['quadratic']+=k*q;S['bilinear']+=k*b
                S['force']+=k*zero
    for r,S in d.items():
        assert S['active']+S['off']==3*M**3*125 and S['force']==-S['bilinear'] and S['quadratic']>0
        # On u=1 inside and 0 outside, naive row disabling retains only the exterior positive force at the cut.
        S['one_sided_net_on_indicator']=S['boundary'];S['symmetric_net_on_indicator']=0
        assert S['one_sided_net_on_indicator']>0
    return d
def check_maps():
    T=table();radii=(2,4,6);box=list(product(range(M),repeat=3));largest=0
    matrices=0
    for axis,n,stage in product(range(3),(-2,-1,1,2),range(10)):
        f={}
        for x in box:
            d=T[((n+2)*10+stage)*25+5*(x[(axis+1)%3]%5)+x[(axis+2)%3]%5]
            j=axis if not d else (axis+(d-1)//2)%3
            s=0 if not d else 1 if d%2==0 else -1
            f[x]=(advance(x,j,s),shift(x,j,s))
        assert len(set(y for y,_ in f.values()))==M**3
        for radius in radii:
            A={x for x in box if dist(x)<=radius**2}
            visible=set()
            for x in A:
                y=x;w=(0,0,0);steps=0
                while True:
                    y,delta=f[y];w=plus(w,delta);steps+=1
                    if y in A:break
                    assert steps<=25*M
                largest=max(largest,steps)
                visible.add(y)
                assert all(0<=k<P for k in w)
            assert visible==A
            matrices+=1
    return dict(induced_permutations=matrices,largest_orbit_return=largest)
if __name__=='__main__':
    out=dict(width=M,center=ctr,edges=check_edges(),routes=check_maps())
    Path('audit.json').write_text(json.dumps(out,indent=1)+'\n');print(out)
