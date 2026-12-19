from pathlib import Path
src=Path('discrete.py').read_text().split("if __name__=='__main__'")[0]
src=src.replace("data=np.load('alt_mixed_1000_4.npz')","data=np.load(case)").replace('replace(1)','replace(which)')
src=src.replace('z0=side*.00010+1j*.00905','z0=side*.00010+1j*(.00925 if tag=="a" else .00855)')
for tag in ['a','b']:
 for mode in ['native','equil']:
  case=f'matched_{tag}_{mode}.npz';which=int(mode=='equil')
  print(case,flush=True)
  exec(src)
  run((.05,1.))
