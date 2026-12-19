import sys,cmath,math,json,struct
delta=math.tau/5
roots=[cmath.exp(-1j*delta*j) for j in range(5)]
def weights():
 w=[1.]
 for _ in range(18):
  v=[0.]*(len(w)+4)
  for i,x in enumerate(w):
   for j in range(5):v[i+j]+=.2*x
  w=v
 c=sum(math.cos(math.tau*j/320)**16 for j in range(-80,80))
 return [c*x for x in w]
def read(row):
 A=B=V=0j
 for j,(h,sites) in enumerate(zip(weights(),row,strict=True),-36):
  values=[sum(z)/len(z) for z in zip(*sites)]
  m=sum(values)*.2
  f=.4*sum(x*r for x,r in zip(values,roots))
  k=roots[j%5]
  A+=h*f;B+=h*k*f;V+=h*k*m
 A*=.005/8;B*=.005/8;V*=.01/8
 phase=2*cmath.phase(V*A*B.conjugate())/delta
 def classify(t=1e-12,err=0):
  if abs(V)>t and min(abs(A),abs(B))>1e-6:return round(phase+2*err)*3%5
 return dict(label=classify(),strict=classify(1e-10),wrongref=classify(err=1),a0=abs(A),b1=abs(B),v=abs(V),phase=phase)
if __name__=='__main__':
 json.dump([read(x) for x in json.load(sys.stdin)],sys.stdout,separators=(',',':'),allow_nan=False)
