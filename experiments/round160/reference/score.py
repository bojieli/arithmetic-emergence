from run import *
import cmath,sys
H=[1.]
for p in range(18):
 t=[0.]*(len(H)+4)
 for i,w in enumerate(H):
  for j in range(5):t[i+j]+=w*.2
 H=t
H=[w*sum(math.cos(math.pi*j/160)**16 for j in range(-80,80))for w in H]
def cells(r):
 return [(complex(r[i],r[i+1]),complex(r[i+2],r[i+3]),r[i+4])for i in range(1,len(r),5)]
def bins(r):
 E=0;I=A=B=V=0j
 for j,(w,(C,F,m)) in enumerate(zip(H,cells(r)),-36):
  rot=cmath.exp(-1j*D*(j%5))
  E+=w*abs(C)**2;I+=w*abs(C)**2*rot;A+=w*F;B+=w*F*rot;V+=w*m*rot
 return [I/E,V*.01/8,A*.005/8,B*.005/8,E*.025]
def phase(z):
 return cmath.phase(z)/D
def code(f,mul):
 return mul*round(2*f)%5
def error(f,r,mul):
 return math.remainder(2*f-pow(mul,-1,5)*r,5)
def reporter(mode,cut,r,z,theta,mul=3):
 return [code(theta,mul) if abs(z)>cut else 5,abs(z)/cut,round(error(theta,r,mul),7) if r!=5 else None]
def gate(i,mode):
 return 1e-12 if mode else (1e-12 if J[i][3]==.001 else 1.024e-9)
def locally(i,observables):
 I,V,A,B,E=observables
 _,a,b,g,n,x,y=J[i];want=a*b%5 if a>=0 and b>=0 and g else 5
 results=[]
 for m,z in enumerate((I,V)):
  use=m or E>1e-6
  p=phase(z);ref=phase(A)-phase(B)
  raw=reporter('raw',gate(i,m),want,z if use else 0,p)
  local=reporter('local',gate(i,m),want,z if use and min(abs(A),abs(B))>1e-6 else 0,p+ref)
  results.append([raw,local])
 return dict(want=want,clock=results[0],mean=results[1],references=[abs(A),abs(B)],phases=[phase(v)for v in (I,V,A,B)],E=E)
def double(i,j,observables):
 _,a,b,g,n,x,y=J[i]
 target=a*b%5 if a>=0 and b>=0 and g else 5
 il,ir=observables[i],observables[j]
 result=dict(jobs=[i,j],want=target)
 for mode,name in enumerate(['clock','mean']):
  p=phase(il[mode])-phase(ir[mode])
  value=min(abs(il[mode]),abs(ir[mode])) if mode or min(il[4],ir[4])>1e-6 else 0
  result[name]=reporter(name,gate(i,mode),target,value,p,4)
 return result
R={};O={};sc={}
for i in range(len(J)):
 p=Path(f'j{i}.gz')
 if not p.is_file() and len(sys.argv)>1:continue
 job,r=json.load(gzip.open(p))
 assert tuple(job)==J[i]
 R[i]=r;O[i]=bins(r[-1]);sc[i]=locally(i,O[i])
 print('single',i,sc[i]['want'],sc[i]['clock'],sc[i]['mean'],'refs',*[round(x,8)for x in sc[i]['references']])
doubles=[]
for i,j in [(k,k+1)for k in range(0,30,2)]+[(30,31),(32,39),(33,40),(34,41),(42,43),(0,35),(36,38),(36,37)]:
 if i in O and j in O:
  z=double(i,j,O);doubles.append(z);print('double',z)
if 36 in R and 37 in R:
 print('symmetry',len(R[36]),[max(abs(u[k]-v[k])for x,y in zip(R[36],R[37])for u,v in zip(cells(x),cells(y)))for k in [0,1,2]])
Path('scores.json').write_text(json.dumps([sc,doubles],indent=1))
