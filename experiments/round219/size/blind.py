from formula import *
from pathlib import Path
import json,subprocess,tempfile,random,hashlib
def solve(jobs):
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/two'
  subprocess.run(['c++','-std=c++17','-O3','reduced.cpp','-o',exe],check=True)
  seq=sorted(jobs)
  rows=subprocess.check_output([exe],input=''.join(' '.join(map(str,v))+'\n'for v in seq),text=True).splitlines()
  return {item:list(map(float,r.split())) for item,r in zip(seq,rows,strict=True)}
def options(L,h,y):
 if h==0:return []
 fits=[]
 for m in range(1,17):
  odd,bond=terms(L,m,h)
  ga=((y-ell*h)-odd)/bond
  if -1e-8<=ga<=.08+1e-8:fits.append((L,m,h,ga))
 return fits
def decide(scores,tol,margin):
 ordered=sorted(scores)
 if not ordered:return [0,0,1,0]
 err,m=ordered[0];gap=(ordered[1][0]-err)if len(ordered)>1 else 1
 return [m if err<tol and gap>margin else 0,m,err,gap]
def read(rec,sol):
 L,h,y,z,ny,nz=rec
 opts=options(L,h,y)
 parity=(y-ny)/2-ell*h;even=(y+ny)/2
 a=decide([(abs(y-first(L,m,h,.032)),m)for m in range(1,17)],1e-11,1e-14)
 b=decide([(abs(parity-terms(L,m,h)[0]),m)for m in range(1,17)],1e-11,1e-14)
 c=decide([(abs(z-sol[j][1]),j[1])for j in opts],1e-11,1e-13)
 g2=next((j[3]for j in opts if j[1]==c[0]),None)
 gp=even/terms(L,b[0],h)[1]if b[0]and h else None
 return [a,b,c,len(opts),g2,gp]
if __name__=='__main__':
 records=json.load(open('records.json'))
 inputs=[];rng=random.Random(51920017)
 for i,r in enumerate(records):
  inputs.append([i,0,r])
  if r[1]==4:
   e=[rng.gauss(0,1)for _ in range(4)]
   for sd in [1e-13,1e-11,1e-9,1e-7]:
    inputs.append([i,sd,r[:2]+[v+sd*j for v,j in zip(r[2:],e)]])
 jobs={j for i,sd,(L,h,y,*_)in inputs for j in options(L,h,y)}
 sol=solve(jobs)
 print('unique candidate second responses',len(sol),'maximum agreement error for tick one',max(abs(z[0]-first(*j))for j,z in sol.items()))
 data=[[i,sd,read(r,sol)]for i,sd,r in inputs]
 p=Path('predictions.json')
 p.write_text(json.dumps(data,separators=(',',':')))
 Path('commit.sha256').write_text(hashlib.sha256(p.read_bytes()).hexdigest()+'  predictions.json\n')
