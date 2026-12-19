from pathlib import Path
import sys
rdir=Path('../../round858/memory')
radius,width,gate,margin=[int(sys.argv.pop(1)) for _ in range(4)]
sys.argv.extend([str(gate),str(margin)])
s=float(sys.argv.pop(1))
src=(rdir/'long.py').read_text()
exec(src.split('raw=')[0])
exec('x,y='+(rdir/'fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
chunk='raw='+src.split('raw=')[1].split('fn=f')[0]
exec(chunk.replace("'./long'","'./tail'").replace('T,gate,margin','T,gate,margin,s,radius,width').replace('T+1,2,125)','T+1,2,65)[:,:,cl]'))
ref=a[0]/np.linalg.norm(a[0])
dphase=R*1e-6/CubicSpline(phase,t)(phase,1)
np.savez_compressed(f'{radius}_{width}_{gate}_{margin}_{tag}_{s}_{h}_{dt}_{T}.npz',z=a@ref.conj(),dz=y@ref.conj(),r=power,dr=np.sum((a.conj()*y).real,1)/power,phase=phase,dphase=dphase,impact=impact)
print(tag,s,h,dt,T,'max perturbation',impact.max(),flush=True)
