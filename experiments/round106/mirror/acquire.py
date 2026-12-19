from pathlib import Path
from random import Random
from concurrent.futures import ThreadPoolExecutor
import math,subprocess,tempfile
modes=['standard','reverse','flat','minusonly','plusonly','slip','independent']
def jobs():
 for L in [6,12,30,60,84,132,216]:
  for kind in modes if L in [12,84] else modes[:1]:
   yield L,kind,1
   if kind=='standard' and L in [12,84]:yield L,kind,5
def cases(L,kind,J):
 r=Random(1062300+100*L+modes.index(kind))
 for a in range(-1,5):
  for b in range(-1,5):
   o=r.randrange(5*L)
   alpha=r.random()*math.tau
   pm=[r.random()*math.tau for i in range(50)]
   pp=pm.copy()
   if kind=='slip':pp=[x+math.tau/5 for x in pm]
   if kind=='independent':pp=[r.random()*math.tau for x in pm]
   mask=dict(plusonly=1,minusonly=2).get(kind,3)
   if J==5 and a!=3:continue
   yield a,b,o,mask,alpha,pp,pm
def name(L,kind,J):return str(L)+'-'+kind+'-'+str(J)+'.bin'
def qval(kind):return dict(reverse=-1,flat=0).get(kind,1)
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as tmp:
  exe=tmp+'/update'
  subprocess.run(['c++','-std=c++17','-O3','field.cpp','-o',exe],check=True)
  def run(job):
   L,kind,J=job
   inp=''.join(' '.join(map(str,[*row[:5],*row[5],*row[6]]))+'\n' for row in cases(*job))
   data=subprocess.check_output([exe,str(L),str(qval(kind)),str(J)],input=inp.encode())
   assert len(data)==(6 if J==5 else 36)*14*L*8
   Path(name(*job)).write_bytes(data)
   print(job,flush=True)
  with ThreadPoolExecutor(4) as workers:list(workers.map(run,jobs()))
