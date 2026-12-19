from response import *
import json
def setup(axis,top,q=.16):
    def eig(q):
        x=q if axis=='X' else 0
        phase=cmath.exp(1j*x)
        vec=[1+0j]*5
        for i in range(200):
            w=[phase*vec[(j+1)%5]+phase.conjugate()*vec[j-1]+(4+2*cos(tau*j/5))*vec[j] for j in range(5)]
            vec=[z/w[0] for z in w]
        l=K*(8-w[0].real)+4*sin(2.5*q)**2+(4*K*sin(q/2)**2 if axis=='W' else 0.)
        if top:l=C-l
        return angle(l)/.8,previous(l).conjugate(),vec,l
    frequency,p,v,l=eig(q)
    hq=1e-5;speed=(eig(q+hq)[0]-eig(q-hq)[0])*.2/(2*hq)
    if axis=='W' and top and q==.16:
        r=json.loads(Path('reference.json').read_text())[0]
        assert abs(r['speed']-speed)<1e-6 and abs(p-complex(*r['previous']))<1e-12
        speed=r['speed'];p=complex(*r['previous']);v=[complex(z) for z in r['cell']]
    return dict(axis=axis,top=top,q=q,frequency=frequency,eigen=l,prev=[p.real,p.imag],cell=[[z.real,z.imag] for z in v],speed=speed)
def jobs(phase):
    m,n,t,amp,gs=[(40,80,32,.2,[.001]),(320,640,1600,.2,[.001,0.]),(500,1000,7232,.2,[.001,0.]),(320,640,1600,.6,[.001,0.]),(320,640,1600,.2,[-.001])][phase]
    cases={}
    for top in (True,False):
        for g in gs:
            for axis in ('W','X'):
                k=f'p{phase}'+('upper' if top else 'low')+axis+str(round(g*1000))
                c=setup(axis,top)
                c.update(m=m,n=n,steps=t,amp=amp,gamma=g,width=9.5)
                cases[k]=c
    return cases
if __name__=='__main__':
    for k,c in list(jobs(1).items())[::1]:print(k,c['speed'],c['eigen'])
