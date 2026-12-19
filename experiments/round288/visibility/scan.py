import numpy as np
def matrix(x,y):
 a=np.zeros((25,25),dtype=complex)
 for j in range(5):
  for z in range(5):
   i=j*5+z
   a[i,(i+5)%25]+=x if j==4 else 1
   a[i,(i-5)%25]+=1/x if j==0 else 1
   a[i,j*5+(z+j)%5]+=y
   a[i,j*5+(z-j)%5]+=1/y
 return a
def singular(x,y,labels=(0,1),steps=8):
 a=matrix(x,y);b=np.eye(25)[[5*i+l for i in range(5) for l in labels]]
 rows=[]
 for j in range(steps):
  rows.append(b);b=b@a/4
  s=np.linalg.svd(np.vstack(rows),compute_uv=False)
  yield sum(s>1.e-11),s[-1] if len(s)==25 else 0.
if __name__=='__main__':
 for t in [0,.2,.5,1.]:
  for u in [0,.1,.2,.25,.5,.8,1.,.11571]:
   print(t,u,*[f'{r}/{s:.4g}' for r,s in singular(np.exp(1j*np.pi*t),np.exp(1j*np.pi*u))])
for labels in [(0,1),(0,2),(0,1,2),(0,1,3)]:
 for x,y in [(1,-1),(-1,1),(1,1),(-1,-1)]:
  a=matrix(x,y).real;b=np.eye(25)[[5*i+l for i in range(5) for l in labels]]
  m=np.vstack([b@np.linalg.matrix_power(a,j) for j in range(6)])
  u,s,v=np.linalg.svd(m,full_matrices=False)
  print(labels,x,y,s[-1])
  if s[-1]<1.e-10:print(np.round((v[-1]/max(abs(v[-1]))).reshape(5,5),4),v[-1]@a@v[-1])
