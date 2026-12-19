from pathlib import Path
base=Path('../../round537/async')
s=(base/'infer.py').read_text().split('nodes,weight=')[0].replace('kernel.so','extend.so').replace('setup.npz','../../round537/async/setup.npz').replace(']*9',']*9+[ct.c_int]').replace('def trajectory(kind,dt)','def trajectory(kind,dt,factor)').replace('-(x[:,None]-y[:,42:])@g','-factor*(x[:,None]-y[:,42:])@g')
s+=(base/'extended.py').read_text().split('from infer import *')[1].split('def solve')[0].replace('5371+i','5411+i').replace('skew[0]=0.','').replace('off-off[0]+2*skew','off-off[0]+2*skew-2*skew[0]').replace('def eq(s,o,skew,n=48,delta=0)','def eq(s,o,factor,n=48,delta=0)').replace('def ev(u):','def ev(u,gain):').replace('delta,5,1.,','delta,5,gain,').replace('return R,J[:,1:]','return R,J').split('    R,J=ev(v)')[0]
Path('helpers.py').write_text(s)
