from pathlib import Path
import tempfile,subprocess,json,math
d=json.loads(Path('source.json').read_text());p=d['params']
cases={(x['family'],x['j']):x for x in d['cases'] if (x['D'],x['L'],x['sub'])==(2,16,32) and x['uy']>0}
def modes(x,t):
 v=x['source'];u=x['probe'];y=x['uy'];ri=1/math.sqrt(1-(.5*x['w']/t)**2);ro=1/math.sqrt(1-(.5*x['a']/t)**2)
 for e in (1,-1):
  for s in (1,-1):
   for k in (0,1):
    b=e*ri*v;a=s*ro*u;r=s*ro*y
    h=-4*y+(4 if k==0 else -4)*r;z=60*v-4*u+(4 if k==0 else -4)*a-60*b
    pop=s*ro*((1+e*ri)/2)**2
    if not k:pop*=((1+s*ro)/2)**2
    else:pop*=(1-ro*ro)/4*math.exp(-(8*math.hypot(a,r)/x['wp'])**2)
    yield [b,a,r,z,h],pop,k,float(e==s==1 and not k)
def calc(cmd,n):
 args=[math.sqrt(p['alpha']*p['W']),n,2048]
 ids={}
 for g in (0,1):
  a=[]
  for j in (0,2):
   x=cases[g,j];a.append([x['source'],x['probe'],x['uy'],0.,0.])
   for t in (16,32,64):
    a.extend(z for z,*_ in modes(x,t))
  args+=[len(a)]+[v for y in a for v in y]
 out=subprocess.check_output([cmd],input=' '.join(map(str,args))+'\n',text=True)
 for line in out.splitlines()[9:]:
  g,j,k,val=line.split();ids[int(g),int(j),k]=float(val)
 result=[];identity=[]
 for (g,j),x in cases.items():
  for station,goal in x['goals'].items():
   ref=goal['value'];gain=.032**2*p['rho']*p['W']*p['beta']**2/p['alpha']*x['energy']*.5/ref
   base=j//2*25
   identity.append(abs(ids[g,base,station]*gain-1))
   for it,t in enumerate((16,32,64)):
    pop=cross=vel=0.
    for i,(z,a,k,b) in enumerate(modes(x,t)):
     val=ids[g,base+8*it+1+i,station]*gain
     vel+=b*val
     if k:cross+=a*val
     else:pop+=a*val
    for L in (16,):
     angle=16*L*t*2*math.asin(.5*x['a']/t)
     result.append(dict(f=g,j=j,d=int(station),L=L,t=t,velocity=vel,population=pop,coherent=pop+cross*math.cos(angle),static=1.))
 return result,max(identity)
with tempfile.TemporaryDirectory() as td:
 cmd=td+'/run'
 subprocess.run(['c++','-O3','-std=c++17','forecast.cpp','-o',cmd],check=True)
 (a,_),(b,z)=[calc(cmd,n) for n in [64,96]]
 delta=max(abs(x[k]-y[k]) for x,y in zip(a,b) for k in ['velocity','population','coherent'])
 print(z,delta)
 assert z<1e-5 and delta<1e-5
 Path('predictions.json').write_text(json.dumps(dict(rows=b,checks=dict(identity=z,quadrature=delta)),indent=2)+'\n')
