from foundation import *
import subprocess,tempfile

def predict(ratios,n=1024):
 peaks=[]
 for rho in ratios:
  A=1.
  for _ in range(10):A-=(A*A*(1.4-.2*math.log(A))-1.4*rho)/(A*(2.6-.4*math.log(A)))
  peaks.append(A)
 times=[i*.2 for i in range(601)]
 cases=[' '.join(map(str,[n,0,A,r]+times)) for A,r in zip(peaks,ratios)]
 with tempfile.TemporaryDirectory() as tmp:
  exe=str(Path(tmp)/'osc')
  subprocess.run(['c++','-O3','-ffp-contract=off','-std=c++17','model.cpp','-o',exe],check=True)
  rows=iter(subprocess.check_output([exe],input='\n'.join(cases),text=True).splitlines())
 rates=[]
 for _ in peaks:
  values=[list(map(float,next(rows).split())) for _ in range(601)]
  rates.append([2*fit(phase([z[k] for z in values])) for k in [0,1]])
 return [dict(peak=a,ratio=r,sensitivity=[x/y-1 for x,y in zip(z,rates[0])]) for a,r,z in zip(peaks,ratios,rates)]
