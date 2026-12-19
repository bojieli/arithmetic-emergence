import glob,numpy as np
for w in [.394591845,.407,.4089,.412,.414]:
    for prefix in ['d_fine','half','far','late']:
        files=glob.glob(f'{prefix}_{w}*.npz')
        if prefix=='d_fine':files=[a for a in files if '15000' in a]
        if not files:continue
        y=np.load(files[0])['y']
        t=y[:,0]
        def win(a,b):return y[(t>=a)&(t<b)].mean(axis=0)
        delta=(win(14000,15000)-win(5000,6000))/9000
        print(w,prefix,'F %.6g loss %.6g work %.6g Ires %.6g Qwidth %.6g Ewidth %.6g Efrac %.6g'%(delta[6],-delta[3],delta[7],delta[8]+delta[9],np.ptp(y[:,10]),np.ptp(y[:,1]),y[-1,6]/y[0,4]))
