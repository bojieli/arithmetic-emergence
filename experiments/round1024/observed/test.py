import sys,numpy as np
sys.path.insert(0,'.')
import rank
norm=np.linalg.norm
rms=lambda a:np.mean(a*a)**.5
for q,tag in zip('lmp',['weak','mixed','pure']):
 R,diag,Y,ray=rank.solve(tag,219,4,.5,.04)
 t=np.arange(220)
 A=R[:,1:].copy()
 for j in range(A.shape[1]):A[:,j]+=np.maximum(0,1-np.abs((t-155)/4-j-1))[:,None]
 s=np.load(f'../../round981/isotropic/states_{tag}_0.5_0.04.npz')
 def read(f):return np.load(f'../../round{f}_{q}200_.04_1080_2.npy')[:,0]
 iso=read(('863/third' if q=='p' else '860/memory')+'/isolated')
 def diff(folder,e):
  z=(read(folder+'/pair')+read(folder+'/inverse'))/2-iso
  return (z-((s[str(e)]+s[str(-e)])/2-s['0.0']))/e**2
 y=diff('938/triple',1.)
 b=diff('978/halfdrive',.5)
 print(tag,'pre',rms(y[:150]),rms(b[:150]),'initial',abs(iso[0]-s['0.0'][0]).max())
 def theory(folder,m):
  return np.load(f'../../round{folder}/fields_{tag}_{m}.npz')['y']
 high=theory('976/stationary','0.5_0.04_4')-theory('981/isotropic','0.5_0.04_1')
 for n in [4,8,16]:
  ix=155+4*np.arange(1,n+1)
  v=np.gradient(R[:,0],axis=0)[ix]
  def ortho(u):
   d=u-v[:,None,:]*((u*v[:,None,:]).sum(2)/(v*v).sum(1)[:,None])[:,:,None]
   return d.transpose(0,2,1).reshape(n*125,-1)
  D=ortho(A[ix,:n])
  Q=ortho(np.stack([y[ix],b[ix],Y[ix]*.0031655**2,high[ix]*.0031655**2],axis=1))
  z,h,l,k=(Q-D@np.linalg.lstsq(D,Q,rcond=None)[0]).T
  print('end',ix[-1],'rms',rms(y[ix]),'joint',rms(z),'fraction',norm(z)/norm(y[ix]),'half mismatch',norm(z-h)/norm(z),'l2 cosine',z@l/norm(z)/norm(l),'l2 residual',norm(z-l)/norm(z),'l246 mismatch',norm(z-k)/norm(z),'gross mismatch',norm(y[ix]-high[ix]*.0031655**2)/norm(y[ix]))
