from pathlib import Path
import json,math
base=json.loads(Path('original.json').read_text())
p=base['params'];original=base['cases'][:4];cases=[]
for L in (1,2,4,8):
 for density,sub,rotate in [(2,8,1),(4,8,1),(2,16,1)]+([(2,8,0),(4,8,0)] if L==1 else []):
  for c in original:
   q=c['k']
   k0=2*math.pi*round(q*L*150/(2*math.pi))/(L*150) if rotate else 0.
   cases.append(dict(side=150,dilation=L,rotate=rotate,scale=density,sub=sub,index=c['index'],k=(q-k0)*L,carrier=k0,physical=q,omega=c['omega']))
Path('design.json').write_text(json.dumps(dict(params=p,cases=cases),indent=2)+'\n')
s=Path('base.cu').read_text()
s=s.replace('dt=1./(DENS*SUB)','dt=1./SUB').replace('64*DENS*SUB','64*STRETCH*SUB').replace('8*DENS*SUB','8*STRETCH*SUB')
s=s.replace('alpha,beta,W,m1,m2','alpha,beta,W,m1,m2,carrier')
s=s.replace('*DENS*DENS;', '*DENS*DENS/(STRETCH*STRETCH);').replace('DENS/12.', 'DENS/(12.*STRETCH)')
s=s.replace(' Z F=P.alpha*(P.W*l-P.m1*A);',''' Z der=grad(q,k,w);double z=P.carrier;
 g+=z*z*norm2(A)+2*z*cross(A,der);
 l=l+(2*z)*Z{-der.y,der.x}-(z*z)*A;
 Z F=P.alpha*(P.W*l-P.m1*A);''')
s=s.replace('for(double&x:pars.nu)','if(scanf("%lf",&pars.carrier)!=1)return 1;\n for(double&x:pars.nu)')
s=s.replace('q,12.,.05,phase','q,12.,.05/pow(double(STRETCH),1.5),phase')
Path('model.cu').write_text(s)
s=Path('base.py').read_text().replace("p['mu2'],*p['nu']","p['mu2'],c['carrier'],*p['nu']").replace("-DSUB={c['sub']}","-DSUB={c['sub']} -DSTRETCH={c['dilation']}").replace("8*c['scale']*c['sub']","8*c['dilation']*c['sub']")
Path('launch.py').write_text(s)
s=Path('raw.py').read_text().split('def main():')[0].replace("8*x['scale']*x['sub']","8*x['dilation']*x['sub']")
Path('reduce.py').write_text(s)
