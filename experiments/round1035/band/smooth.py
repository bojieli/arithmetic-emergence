from evaluate import *
import run,model
def fixed(z,r):
 p=run.phase(z)
 x,y=r
 j=np.searchsorted(x,p).clip(1,len(x)-1)
 j-=np.abs(x[j-1]-p)<np.abs(x[j]-p)
 def interp(j):
  ix=j.clip(8,len(x)-8)[:,None]+np.arange(-8,8)
  xi=x[ix];k=np.arange(16)
  w=xi[:,:,None]-xi[:,None,:];w[:,k,k]=1
  A=(p[:,None]-xi)[:,None,:]/w;A[:,k,k]=1
  return np.einsum('ij,ijk->ik',np.prod(A,axis=2),y[ix])
 f=(interp(j)+interp(j+1))/2
 return f[:,0],np.column_stack([run.features(z)[:,1:],z.mean(1)])-f[:,1:]
old=model.emit
model.emit=fixed
s=Path('calibrate.py').read_text().split("if __name__")[0]
def compute(d):
 dic={}
 exec(s.replace("d=.00002","d="+str(d)),dic)
 return np.stack([dic['calibration'](q) for q in 'lmp'])
B=compute(2e-5)
for d in [1e-5,4e-5]:
 D=compute(d)
 print('relative change',d,np.linalg.norm(D-B,axis=2)/np.linalg.norm(B,axis=2))
np.save('calsmooth.npy',B)
model.emit=old
evaluate('smooth')
