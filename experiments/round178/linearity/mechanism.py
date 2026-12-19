from evaluate import *
def panel(t):
 group=[]
 for n,j,sep,off in jobs:
  if n.startswith(('offset','ctl')) or j[1:3]!=[0,0]:continue
  z=complex(*signals(n,'truth')[t][2:4]);a,b,l=j[-3:]
  group.append([n,z,cmath.exp(1j*(l-a)),cmath.exp(2j*(l-b))])
 print('t',t,'samples',len(group))
 for i in [2,3]:
  d=[v[1]/v[i]for v in group]
  mean=sum(d)/len(d);coherence=abs(sum(z/abs(z)for z in d))/len(d)
  print('phase type',i,'coherence',round(coherence,6),'mean',mean*1e9,'worst phase error modulo pi',max(abs(cmath.phase(z*z))for z in d)/2)
  if i==3:
   hits=0
   for n,z,p,q in group:
    X=signals(n,'truth')[t]; lab=decoded(X)[1][0]
    a=signals(n,'pred')
    if a:
     f=a[t].copy();f[2:4]=[q.real,q.imag]; y=decoded(f)[1][0]
     hits+=y==lab
   print('parameter free alias with second order references',hits)
for t in [374,384,385,386]:panel(t)
print('phase-only model on 38.5')
for n,j,sep,off in jobs:
 if n.startswith(('offset','ctl'))or j[1:3]!=[0,0]:continue
 a,b,l=j[-3:]
 y=3*round(2*(a+l-2*b)/D)%5
 print(n,y,decoded(signals(n,'truth')[385])[1][0])
for n in ['synth10','synth9','synth11']:
 x=signals(n,'higher')
 if x:print('synthetic',n, *[complex(*x[t][2:4])*1e9 for t in (384,385,386)])
for n in ['full5','full2','challenge/h0','challenge/h5','offset0','offset1','offset2','offset3']:
 x=signals(n,'higher')
 if x:
  y=signals(n,'pred')
  z=signals(n,'truth')
  print('t385 V1, V3, total, measured',n,*[complex(*u[385][2:4])*1e9 for u in [y,{385:[0,0,*[x[385][i]-y[385][i]for i in [2,3]]]},x,z]])
