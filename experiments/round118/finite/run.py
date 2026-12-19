from math import log,cos,sin,pi,sqrt,acos
from pathlib import Path
import json,tempfile,subprocess
root=Path(__file__).resolve().parent
K=.20890894205034952
C=12*(1+K)
A=84.79318771573914
B=35.209983648649875
U=[A,B,-B,-A]
fp=lambda u:-.8+.2*log(abs(u))
r=1+.04*fp(A)
e=[2/(1+r),2*r/(1+r)]
e+=e[::-1]
mean=lambda a:sum(a)/len(a)
Z=1/mean([1/(e[i]*e[i-1]) for i in range(4)])
E2=mean([u*u for u in e])
E3=mean([u**3 for u in e])
a,b=C-fp(A)-25,C-fp(B)-75
f,g=.1*e[0]**2/A,.1*e[1]**2/B
x,y=(b*f-25*g)/(a*b-625),(a*g-25*f)/(a*b-625)
d=[x,y,-y,-x]
G=mean([t**4/(30*u*u)-.2*t*t*s/u for t,s,u in zip(e,d,U)])
D=C*mean([a*b*b for a,b in zip(e,d)])
def cell(r):
    a=[1.]*5
    for _ in range(400):
        b=[a[(j+1)%5]+a[(j-1)%5]+(4+2*cos(2*pi*r*j/5))*a[j] for j in range(5)]
        a=[v/b[0] for v in b]
    return a,K*(2-a[1]-a[-1])
if __name__=='__main__':print(Z,E2,E3,G,D,d,cell(1))
def field(kind):
    a,l=cell(1)
    b,m=cell(2)
    def point(i,j):
        v=a[i]*cos(2*pi*j/5)
        w=b[i]*cos(4*pi*j/5)
        return [20,v,10*v,10*(v+w),-10*(v+w),1+5*v][kind]
    return [point(i,j) for i in range(5) for j in range(5)]
def micro():
    rows=[]
    for kind in range(6):
        for n in (1,2,4,8,16,32,64,128,256,512,1024,2048):
            for g in (-.001,0,.001):
                rows.append([kind,1/n,g,32*n,x,e[0],*field(kind)*2])
    data=''.join(' '.join(map(str,t))+'\n' for t in rows)
    with tempfile.TemporaryDirectory() as folder:
        exe=folder+'/micro'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'micro.cpp'),'-o',exe],check=True)
        with (root/'raw.txt').open('w') as out:
            subprocess.run([exe],input=data,text=True,stdout=out,check=True)
if __name__=='__main__':micro()
def slow():
    rows=[[kind,g,n,*field(kind)] for kind in range(6) for g in (-.001,0,.001) for n in (2048,4096)]
    data=''.join(' '.join(map(str,t))+'\n' for t in rows)
    with tempfile.TemporaryDirectory() as folder:
        exe=folder+'/slow'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'slow.cpp'),'-o',exe],check=True)
        return [list(map(float,t.split())) for t in subprocess.check_output([exe],input=data,text=True).splitlines()]
def measure(table):
    a,b,c=table
    return dict(zero=b[-2],plus=c[-2],odd=(c[-2]-a[-2])/2,even=(a[-1]+c[-1])/2-b[-1],proj=c[-1])
def score():
    raw=[list(map(float,t.split()))[:-1] for t in (root/'raw.txt').read_text().splitlines()]
    macro=slow()
    result=[]
    for k in range(6):
        ref=[measure([r for r in macro if r[0]==k and r[2]==N]) for N in (2048,4096)]
        seq=[dict(eps=1/n,**measure([r for r in raw if r[0]==k and r[1]==1/n])) for n in [2**i for i in range(12)]]
        print(k,ref[-1],seq[-1])
        result.append(dict(k=k,ref=ref,seq=seq))
    (root/'results.json').write_text(json.dumps(dict(macro=macro,result=result),indent=2)+'\n')
if __name__=='__main__':score()
