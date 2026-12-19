import sys,numpy as np
sys.path.insert(0,'../../round950/age')
from ages import load
def ages(folder,k):
 a=[]
 for tag in ['pair','inverse']:
  b=[]
  for q in 'lmp':
   rec=np.loadtxt(f'../../round{folder}/{tag}_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)
   assert np.max(abs(rec[:,0,:,3]))<1e-5
   x=load(folder+'/'+tag,q,1080,k)
   print(folder,k,tag,q,'pre max',np.max(abs(x[:60])),'late',x[992:1073].mean(0))
   b.append(x[992:1073].mean(0))
  a.append(b)
 return np.array(a)
def compare(x,y):
 for s,f in [(1,4),(-1,2)]:
  a,b=[(z[0]+s*z[1])/2 for z in (x,y)]
  err=np.linalg.norm(a-f*b,axis=0)/np.linalg.norm(a,axis=0)
  print('even' if s==1 else 'odd','full',a,'half',b,'relative error',err,'pass',err<.1)
  if s==1:print('M pass',130<b[1,1]<160)
if __name__=='__main__':
 for k in [0,1]:compare(ages('938/triple',k),ages('978/halfdrive',k))
