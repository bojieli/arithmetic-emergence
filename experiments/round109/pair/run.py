from pathlib import Path
import math,subprocess,tempfile,json
from math import sin,cos,pi,log
root=Path(__file__).resolve().parent
K=.20890894205034952
C=12*(1+K)
A,B=84.79318771573914,35.209983648649875
U=[A,B,-B,-A]
fp=lambda t:-.8+.2*log(abs(U[t%4]))
e=[1,1+.04*fp(0)];e+=e[::-1]
def lam(q):return 4*K*sin(q/2)**2+4*sin(2.5*q)**2
def design(r,q):
    # R104 charged lower cell and negative phase frequency convention
    a=[1]*5
    for _ in range(400):
        b=[a[(j+1)%5]+a[(j-1)%5]+(4+2*cos(2*pi*r*j/5))*a[j] for j in range(5)]
        a=[v/b[0] for v in b]
    def mode(q):
        l=K*(8-b[0])+lam(q)
        p,t,v,w=1,0,0,1
        for k in range(4):
            g=2+.04*(fp(k)-l)
            p,t,v,w=g*p-v,g*t-w,p,t
        theta=math.acos((p+w)/2)
        return theta,(cos(theta)-p)/t,-sin(theta)/t
    theta,re,im=mode(q)
    v=.2*(mode(q+1e-5)[0]-mode(q-1e-5)[0])/1.6e-5
    return [v,re,im]+a
cases=[(50,24,20,1,.1,0),(50,24,20,1,.1,pi),(50,24,20,1,.1,.7),(50,24,20,.5,.05,0),
       (60,24,20,1,.1,0),(50,24,15,1,.1,0),(60,24,25,1,.1,0),
       (60,4,20,5,.5,0),(60,4,20,5,.5,pi),(80,4,20,5,.5,0)]
def generate():
    data=''.join(' '.join(map(str,[i,*c,*design(1,0),*design(2,0)]))+'\n' for i,c in enumerate(cases))
    with tempfile.TemporaryDirectory() as d:
        exe=d+'/pair'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'pair.cpp'),'-o',exe],check=True)
        with (root/'raw.txt').open('w') as out:
            subprocess.run([exe],input=data,text=True,stdout=out,check=True)
if __name__=='__main__':generate()
import cmath
def score():
    raw={}
    for line in (root/'raw.txt').read_text().splitlines():
        r=list(map(float,line.split()))
        if len(r) in (7,13):raw[tuple(map(int,r[:5]))]=r[5:]
    result=[]
    for i,(n,T,d,alpha,beta,phi) in enumerate(cases):
        if (i,1,1,1,T) not in raw:break
        rows=[]
        for k in range(T+1):
            l=raw[i,0,0,0,k]
            ref=complex(*l[:2])
            pred=1e-6*complex(*l[2:4])
            def state(on,g):
                return (complex(*raw[i,on,1,g,k])-complex(*raw[i,on,-1,g,k]))/2
            g0,gm,gp=[state(1,g)-state(0,g) for g in (0,-1,1)]
            even=.5*(gm+gp)-g0
            plus=gp-g0
            odd=.5*(gp-gm)
            def ang(g):return -cmath.phase(state(1,g)/state(0,g))
            row=dict(tick=k,ref=abs(ref),overlap=l[4],leak=l[5],probe=l[6],neutral=.001*l[7],
                     phase_plus=ang(1),phase_zero=ang(0),phase_even=.5*(ang(1)+ang(-1))-ang(0),phase_pred=-(pred/ref).imag)
            for label,z in [('control',g0),('physical',gp),('plus',plus),('odd',odd),('even',even),('pred',pred),('err',even-pred)]:
                row[label]=abs(z)
                if label in ('even','pred'):row[label+'_z']=[z.real,z.imag]
            rows.append(row)
        def norm(key,j):return math.sqrt(sum(r[key]**2 for r in rows[:j+1]))
        z=dict(n=n,d=d,alpha=alpha,beta=beta,phi=phi,T=T,rows=rows,
          first_possible_direct=math.ceil((d-6-3)/5),
          first_possible_wrap_direct=math.ceil((n-d-6-3)/5),
          first_possible_wrap_full=math.ceil((n-d-6-3)/10),
          earliest_self_wrap=math.ceil((n-6-3)/10))
        for j in (x for x in (4,8,12,16,24) if x<=T):
            v={k:norm(k,j) for k in ('even','physical','pred','control','odd','err','ref')}
            v['relative_error']=v['err']/v['pred'] if v['pred'] else None
            z[f't{j}']=v
        result.append(z)
        print(i,'peak',max(v['even'] for v in rows),'error',z[f't{T}']['relative_error'],'final phases',rows[-1]['phase_plus'],rows[-1]['phase_zero'],rows[-1]['phase_even'],rows[-1]['phase_pred'])
    if len(result)==len(cases):
        (root/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    return result
if __name__=='__main__':score()
