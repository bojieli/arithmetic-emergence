from pathlib import Path
import numpy as np
from ast import literal_eval
def compute(stem):
 a=np.load('../'+'../round1103/moving/compact/'+stem+'.npz')
 q=a['nominal'][:,:2]
 phase=-np.unwrap(np.arctan2(q[:,1],q[:,0]))
 phase-=phase[0]
 assert np.all(np.diff(phase)>0) and np.max(phase[12:]-phase[:-12])<2*np.pi
 return phase,float(np.sqrt(1-a['params'][3]**2))
for line in Path('nesting.log').read_text().splitlines():
 if not line.startswith('nested'):continue
 label,name,gap,_,outer,row=line.split(' ',5)
 ref={'moving':'rest','match':'rest','timem':'timer','finem':'finer','widem':'wider','symm':'symr','freem':'freer'}[name]
 (p,s),(q,t)=compute(ref),compute(name)
 if outer=='moving':(p,s),(q,t)=(q,t),(p,s)
 ppm,a,b,i,j,A,B,left,right=literal_eval(row)
 assert p[a]<=q[i]<q[j]<=p[b]
 assert min(a,i)>=2000 and max(b,j)<=8000 and min(A,B)>=int(gap)
 assert abs((b-a)*s-A)<1e-10 and abs((j-i)*t-B)<1e-10
 assert abs(1e6*(B-A)/(B+A)-ppm)<1e-7
 if name in ['moving','timem','finem','widem'] and gap=='1000':assert ppm>675
 print(name,gap,'margins',q[i]-p[a],p[b]-q[j],'incompatible at 500ppm',B*.9995>A*1.0005)
