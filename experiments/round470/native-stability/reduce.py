import numpy as np,glob,os
os.makedirs('series',exist_ok=True)
for f in sorted(glob.glob('sat*.dat')):
 d=np.loadtxt(f,skiprows=1)
 np.savez_compressed('series/'+f+'.npz',sampled=d[::10],energies=d[:,[0,1,4,5,6]],projection=d[(d[:,0]>=6000)&(d[:,0]<=9000),7:])
