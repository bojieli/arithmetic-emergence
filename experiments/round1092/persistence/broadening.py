from pathlib import Path
s=Path('noise.py').read_text().replace("out=Path('noise')","out=Path('curvature')")
s=s.replace(' angle=np.zeros',' curv=np.zeros((2,881,n))\n noise2=np.random.default_rng([1092,index,7])\n angle=np.zeros')
s=s.replace('  y=(pos-z[q])/h;w=0.', '''  def get(u):
   return (H[0]@np.log(np.sum(abs(u)**2,axis=2)).T)*-1
  curv[0,t]=get(u)
  q0=q[0];eta=noise2.normal(size=(repeats,7,25,2)).view(complex).reshape(repeats,7,25)
  curv[1,t]=get(W[t,q0+k]+np.tile(eta,(len(levels),1,1))*s[:,None,None])
  y=(pos-z[q])/h;w=0.''')
s=s.replace(" h=z[1]-z[0]"," h=z[1]-z[0]").replace("  q0=q[0];eta=","  k=np.arange(-3,4);q0=q[0];eta=")
s=s.replace(" np.savez_compressed(str(f)+'.tmp',y=y,s=levels)",''' stats=np.array([np.median(curv[:,lo:hi],axis=1) for lo,hi in [(0,51),(500,681),(700,881)]]).reshape(3,2,len(levels),repeats)
 assert np.max(abs(np.load("noise/"+p.name)["y"]-y))<1e-10
 np.savez_compressed(str(f)+'.tmp',curv=stats,s=levels)''')
exec(s)
