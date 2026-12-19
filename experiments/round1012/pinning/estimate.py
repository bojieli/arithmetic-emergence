from phase import *
def pred(x,den):
 return np.stack([x.sum(-1),x[:,:,1:].sum(-1),x.sum(-1)-2*x[:,:,0]],axis=-1)*(-580*c)/den
for n in cfg:
 for tag in ['pure','mixed','weak']:
  aa=[np.load(p) for p in sorted(Path('.').glob(f'{tag}_{n}_*.npy'))]
  if not aa:continue
  x=np.array(aa)
  y=np.load(f'../../round1001/gauge/{n}_{tag}_2.npz')['x']
  z=pred((x[:,1]-x[:,0])/.8,y[0,:4].sum())
  print(n,tag,len(x),'initial, avg, std (energy potential potential−K), weighted avg',np.round(np.r_[z[0,0],z.mean(0)[0],z.std(0)[0],z.mean(0)[1]],7))
