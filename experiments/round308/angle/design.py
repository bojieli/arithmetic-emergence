from config import *
from pathlib import Path
import math,json,subprocess,tempfile
p=json.loads(Path('original.json').read_text())['params']
W=p['W'];alpha=p['alpha'];beta=p['beta'];rho=p['rho'];speed=math.sqrt(alpha*W)
families=[[(1.0625,-.9375,.5),(1.0625,-.9375,-.5),(1.0625,.9375,.5),(1.0625,.9375,-.5),(1.0625,-1.0625,0.),(0.,0.,0.)]]*2
def cell(r):
 mu,_,_,_,c=mode(r,0,1)
 h=[t*t for t in c];b=[K/4*((v-c[j-1])**2+(v-c[(j+1)%5])**2+4*v*v*(1-math.cos(2*math.pi*r*j/5))) for j,v in enumerate(c)]
 def proj(x):return [sum(u*(math.sqrt(2)*math.cos(2*math.pi*l*j/5) if l else 1.) for j,u in enumerate(x))/5 for l in range(3)]
 return mu,proj(b),proj(h)
def calc(cmd,cut,quad):
 args=[speed,cut,quad]
 for group in families:args.extend([len(group)]+[v for pair in group for v in pair])
 lines=subprocess.check_output([cmd],input=' '.join(map(str,args))+'\n',text=True).splitlines()
 E=.05**2*cell(1)[2][0]*cell(1)[0]*float(lines[0])
 samples={}
 for row in lines[1:9]:
  w,D,*a=row.split();samples[int(w),int(D)]=tuple(map(float,a))
 goals={}
 for row in lines[9:]:
  g,i,d,integral=row.split();g=int(g);i=int(i);d=int(d)
  a,b,y=[v/speed for v in families[g][i]]
  scalar=(1-a*a)*(1-b*b-y*y);rank=(1-a*b)**2
  coeff=.032**2*rho*W*beta**2/alpha*E*.5*float(integral)
  goals[g,i,d]=dict(value=coeff,lapse=1.,scalar=scalar,rank=rank,tensor=2*rank-scalar)
 return goals,E,samples
def kinematic(v,mu,L):
 w=math.sqrt(alpha*mu/(1-(v/speed)**2))
 k=v*w/speed**2
 k0=2*math.pi*round(k*L*150/(2*math.pi))/(L*150)
 return w,k,k0
def design():
 with tempfile.TemporaryDirectory() as path:
  cmd=path+'/forecast'
  subprocess.run(['c++','-O3','-std=c++17','forecast.cpp','-o',cmd],check=True)
  seq=[calc(cmd,n,q) for n,q in [(40,1024),(64,1024),(96,2048)]]
 goals,E,samples=seq[-1]
 delta=[max(abs(a[0][k]['value']/b[0][k]['value']-1) for k in goals) for a,b in zip(seq,seq[1:])]
 cases=[]
 for family,group in enumerate(families):
  m1,b1,h1=cell(1+family);m2,b2,h2=cell(2-family)
  ws,wp=(12,5) if not family else (10,6)
  for L,D,sub in [(16,2,32),(8,2,32),(16,2,16),(16,2,64),(32,2,32),(16,4,32)]:
   for j,(v,u,y) in enumerate(group):
    if j==5 or ((L,D,sub)!=(16,2,32) and y<=0):continue
    w,k,k0=kinematic(v,m1,L);a,_,_=kinematic(math.hypot(u,y),m2,L)
    b=u*a/speed**2;by=y*a/speed**2
    def periodic(value):return 2*math.pi*round(value*L*150/(2*math.pi))/(L*150)
    b0=periodic(b);by0=periodic(by)
    x=L/D;S,r1,r2=samples[ws,D];phase=x*(k-k0)
    gradient=2*((4/3)*(3-r1*(2+math.cos(phase)))-(1/12)*(3-r2*(2+math.cos(2*phase))))/x**2
    gradient+=k0*k0+2*k0*(8*r1*math.sin(phase)-r2*math.sin(2*phase))/(6*x)
    mass=S*x**3*h1[0]
    factor=.5*mass*(w*w/alpha+m1+W*gradient)
    A=math.sqrt(E/factor)
    Ainf=.05*(12/ws/L)**1.5*math.sqrt(cell(1)[0]*cell(1)[2][0]/((m1+W*k*k)*h1[0]))
    offset=(60*v-4*u)*D
    assert abs(offset-round(offset))<1e-8
    cases.append(dict(by=by,by0=by0,uy=y,offsety=round(-4*y*D),static={d:goals[family,5,d]["value"] for d in ((24,30) if family==0 else (18,28))},family=family,j=j,L=L,D=D,sub=sub,ws=ws,wp=wp,source=v,probe=u,
        A=A,Ainf=Ainf,mass=mass,gradient=gradient,energy=E,w=w,k=k,k0=k0,a=a,b=b,b0=b0,m1=m1,m2=m2,
        emission=[b1,[.5*W*t for t in h1]],reception=[[4*t/h2[0] for t in b2],[t/h2[0] for t in h2]],
        Q=.01**2*a*samples[wp,D][0],offset=round(offset),
        goals={d:goals[family,j,d] for d in ((24,30) if family==0 else (18,28))}))
 ranks=[(16,2,32),(8,2,32),(16,2,16),(16,2,64),(32,2,32),(16,4,32)]
 cases.sort(key=lambda x:(ranks.index((x['L'],x['D'],x['sub'])),(-1 if x['j']==4 else x['j']),x['family']))
 check=json.loads(Path('collinear.json').read_text())
 check=max(abs(goals[x['family'],4,int(d)]['value']/value['value']-1) for x in check['cases'] if x['j']==0 for d,value in x['goals'].items())
 assert check<1e-8 and delta[-1]<1e-5
 return dict(params=p,cases=cases,quadrature=delta,axial=check)
if __name__=='__main__':
 x=design();print(x['quadrature']);Path('design.json').write_text(json.dumps(x,indent=2)+'\n')
