import glob,numpy as np
for f in sorted(glob.glob('*_12000.txt')+glob.glob('*_50000.txt')):
    Y=np.loadtxt(f,skiprows=1)
    if len(Y)-1!=int(f[:-4].split('_')[-1]):continue
    Z=Y[::20]
    np.savez_compressed('energy_'+f[:-4]+'.npz',y=Z)
    e0=Y[0,4]
    print(f,'E50/E0 initial,late,sd,min,max %.6f %.6f %.6f %.6f %.6f'%(Y[0,1]/e0,np.mean(Y[-2000:,1])/e0,np.std(Y[-2000:,1])/e0,np.min(Y[-2000:,1])/e0,np.max(Y[-2000:,1])/e0),'flux200/E0 %.6f absorber %.6f residual %.6g'%(Y[-1,6]/e0,Y[-1,7]/e0,(Y[-1,6]+Y[-1,3]-Y[0,3])/e0))
