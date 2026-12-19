from pathlib import Path
s=Path('phase.py').read_text().split("if __name__")[0]
s=s.replace('return X.transpose(0,2,1)','''X+=A[:,0,lookup].mean(1)[None,None,:]*np.array([1.,0.])[:,None,None]
 return X.transpose(0,2,1)''')
s+="""
if __name__=='__main__':
 n=int(sys.argv[1])
 for tag in ['pure','mixed','weak']:
  x=np.array([scan(n,tag,[-.4,.4],theta=2*np.pi*k/17) for k in range(17)])
  np.save(f'loaded_{tag}_{n}.npy',x)
"""
Path('loaded.py').write_text(s)
