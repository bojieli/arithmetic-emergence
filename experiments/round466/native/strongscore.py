from score import *
for f in sorted(glob.glob('d_strong*.npz')+glob.glob('d_below*_4_*.npz')):
    _,tag,w,*_=f.split('_')
    y=np.load(f)['y']
    print(w,'pred %.6g Etot %.7g I %.6g dQ %.5g dE50 %.6g integrated_F %.6g'%(predict(tag,float(w),4),y[0,4],y[0,8],np.ptp(y[:,-1]),np.ptp(y[:,1]),y[-1,6]))
