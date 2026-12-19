from pathlib import Path
s=Path('wave.py').read_text()
s=s.replace(" f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*"," j=np.minimum(np.floor(r/.02).astype(int),19999)\n z=np.clip(r/.02-j,0,1)\n f=((1-z)*U[:,:,j]+z*U[:,:,j+1])*").replace("k+f'pilot","k+f'interp")
exec(s)
