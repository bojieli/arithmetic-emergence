from equilibrium import *
from glob import glob
x,y=np.indices((5,5));idx=np.arange(25);opp=(5*((-x)%5)+(-y)%5).ravel()
sub=idx[idx<=opp]
def export(f):
 d=np.load(f)
 r=d['r'];raw=d['A'].copy();raw[:,0]-=1
 cs=CubicSpline(np.r_[-r[:3][::-1],r],np.concatenate([raw[:3][::-1],raw]))
 rr=np.arange(20001)*.02
 a,b=cs(rr),cs(rr,1)
 u=np.clip((rr-200)/80,0,1)[:,None,None]
 b[:,3:]=b[:,3:]*np.cos(u*np.pi/2)**2-a[:,3:]*np.sin(u*np.pi)*np.pi/160
 a[:,3:]*=np.cos(u*np.pi/2)**2
 l=lookup[sub%5]
 np.savez_compressed(f.split('_4_')[0],A=a[:,:,l],B=b[:,:,l],w=d['w'])
def prepare(f,mode,seed=0):
 if mode=='mapped':d=np.load('../../round494/moving/'+f+'.npz')
 else:d=np.load(f+'_'+mode+'.npz')
 l=np.searchsorted(sub,np.minimum(idx,opp))
 a=CubicSpline(np.arange(20001)*.02,d['A'])(np.arange(1601)*.25)
 X=np.zeros((4,1601,25,5));X[0]+=a[:,0,l,None]
 for j in range(1,5):
  z=2*(a[:,2*j-1,l,None]+1j*a[:,2*j,l,None])*np.exp(4j*np.pi*j*np.arange(5)/5)
  X[0]+=z.real;X[1]+=j*d['w']*z.imag
 if mode=='mapped':
  U=np.load('../../round602/abelian/map.npy')
  p=np.arange(125).reshape(5,5,5).transpose(1,0,2).ravel()
  X=(X.reshape(-1,125)@U[p][:,p].T).reshape(X.shape)
 X.transpose(0,2,3,1).copy().tofile(f+'_'+mode+'.bin')
def code():
 C=make(1)[1]
 pairs=[np.flatnonzero(abs(row)>1e-11) for row in C]
 print('stencil',len(pairs[0]))
 s=Path('../../round594/static/test.cpp').read_text()
 i=s.index(' if(changed)');j=s.index(' for(int c=0;c<C;c++){\n   int *z=',i)
 s=s[:i]+s[j:]
 idxs='constexpr int links[125]['+str(len(pairs[0]))+']={'+','.join('{'+','.join(map(str,p))+'}' for p in pairs)+'};'
 coeff='constexpr double wt[125]['+str(len(pairs[0]))+']={'+','.join('{'+','.join(map(str,C[i,p]*.5))+'}' for i,p in enumerate(pairs))+'};'
 s=s.replace('void force(',idxs+'\n'+coeff+'\nvoid force(')
 s=s.replace('   int *z=nn[c];','''   int *z=nn[c];
   for(int i=1;i<N;i++)b[c][i]=0;
   for(int j=0;j<'''+str(len(pairs[0]))+''';j++){
    auto src=g[links[c][j]];
    double w=wt[c][j];
    for(int i=1;i<N;i++)b[c][i]+=w*src[i];
   }''').replace('(M(g)+(changed?b[c-c%5][i]:0))','b[c][i]').replace('if(mode=="mapped")','if(false)')
 Path('run.cpp').write_text(s)
if __name__=='__main__':
 for f in sorted(glob('*_4_500.npz')):export(f)
 for f in ['pure','mixed','weak']:
  for mode in ['mapped','uniform','solo']:prepare(f,mode)
 code()
