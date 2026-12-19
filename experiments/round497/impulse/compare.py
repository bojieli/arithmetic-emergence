import glob,numpy as np
for name in sorted(glob.glob('check*.npz')):
 _,w,D,v,h,dt,L,T=name.split('_')
 r=np.load(f'../../round493/direct/axis_{w}_{v}_{h}_{dt}_fresh.npz')
 d=np.load(name)
 z=r['z'];sl=abs(z)<35
 assert abs(z[sl]-d['z'][abs(d['z'])<35]).max()==0
 print(name,abs(d['W'][:,abs(d['z'])<35]-r['W'][:,sl]).max())
