from pathlib import Path
import numpy as np, sys,csv
from scipy.integrate import cumulative_simpson
sys.path.insert(0,'../../round1319/feedback')
from series import pairs,m,M
def derivative(x,n):
 d=np.empty_like(x)
 for i in range(n+1):
  y=(np.arange(n+1)-i)*.5
  w=np.linalg.solve(np.vander(y,increasing=True).T,np.eye(n+1)[1])
  if i<n//2:d[i]=w@x[:n+1]
  elif i>n//2:d[i-n-1]=w@x[-n-1:]
  else:d[i:-i]=np.lib.stride_tricks.sliding_window_view(x,n+1,axis=0)@w
 return d
def calc(file,case):
 raw=np.fromfile(file,dtype='<f8').reshape(9601,383)
 P=pairs[case]
 assert abs(P@P.T/125-.5*np.eye(4)).max()<1e-12
 def proj(x):return x@(P[::2]+1j*P[1::2]).T/125
 X=1+raw[:,8:133]
 a=X.mean(axis=1,keepdims=True)
 q=proj(X-1);v=proj(raw[:,133:258]);z=q-1j*v/m
 phase=np.unwrap(np.angle(z),axis=0)
 def windows(f):return f[4800:]-f[2400:-2400]-(f[2400]-f[0])
 den=phase[2400]-phase[0]
 def rates(force):
  y=-(force/(m*z)).real
  return windows(cumulative_simpson(y,dx=.5,axis=0,initial=0))/den*1e6
 def graph(x):return proj(-.5*x*((x*x)@M))
 G=graph(X)
 base=-m*m*a*a*q
 sub=a+2*((X-1)@P.T/125)@P
 only=graph(sub)
 spatial=rates(derivative(v,12)-G)
 diff=abs(spatial-rates(derivative(v,8)-G)).max()
 def expand(r):return np.column_stack([r,r[:,0]-r[:,1]])
 true=expand(windows(phase)/den*1e6)
 terms={k:expand(value) for k,value in dict(spatial=spatial,mean=rates(base+m*m*q),carrier=rates(only-base),others=rates(G-only),nonlinear=rates(G-base)).items()}
 closure=abs(true-sum(terms[k] for k in ['spatial','mean','carrier','others'])).max()
 print(file.stem,'closure',closure,'sensitivity',diff)
 assert closure<10 and diff<1
 for i,name in enumerate(('ordinary','central','pair')):
  j=abs(true[:,i]).argmax()
  row=dict(launch=file.stem,branch=name,end=2400+j/2,measured=true[j,i],closure=closure,sensitivity=diff)
  for k,val in terms.items():
   row[k]=val[j,i];row[k+'_span']=np.ptp(val[:,i])
  print(name,row['end'],round(row['measured'],1),*[round(row[k],1) for k in terms])
  yield row
rows=[]
for i in [0,3,5,6]:rows.extend(calc(Path(f'../../round1321/flux/case{i}.bin'),i))
for p in sorted(Path('../../round1322/balance').glob('run*.bin')):rows.extend(calc(p,3))
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
