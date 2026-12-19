import glob,numpy as np
for f in sorted(glob.glob('*.well')):
    y=np.loadtxt(f,skiprows=1)
    print(f)
    for t in range(0,3200,400):
        z=y[(y[:,0]>=t)&(y[:,0]<t+400)]
        if len(z)<1000:continue
        print('t',t,'left right E20 E80 Etot Q80 work')
        for op in (np.min,np.max):
            print(op.__name__,*[f'{v:.7g}' for v in op(z[:,[4,5,1,3,6,10,9]],axis=0)])
