from balance import *
import glob
def predict(tag,w,N):
    d=np.load(f'{tag}_{w}_{N}.npz')
    r,X=d['r'],d['X']
    h=r[1]-r[0]
    A=X[-1]@coeff(N).T
    U=0
    for j in range(2,N+1):
        mu,W=np.linalg.eigh(M(2*j))
        klocal=(j*w)**2-mu*X[-1,:,0].mean()**2
        if np.any((klocal>0)&((j*w)**2<mu)):print('REJECT',w,j)
        z=np.exp(2j*np.arcsin(h*np.sqrt(klocal+0j)/2))
        U+=8*np.pi/5*j*w*np.sum(z.imag/h*abs((A[:,j]@W)*r[-1])**2)
    return U
if __name__=='__main__':
 for w in [.394591845,.407,.4089,.412,.414]:
    print('profile',w, 'outgoing P near wide fine h4 and near h5',*[predict(tag,w,N) for tag,N in [('near',4),('wide',4),('fine',4),('near',5)]])
    for f in sorted(glob.glob(f'd_*_{w}_*.npz')):
        y=np.load(f)['y']; t=y[:,0]
        interval=t<=1600
        lo=y[interval]
        s=f.split('_')
        h,dt=map(float,s[4:6])
        P=(y[t>t[-1]-500,6].mean()-y[(t>500)&(t<1000),6].mean())/(t[-1]-1000)
        late=(y[t>14000,6].mean()-y[(t>5000)&(t<6000),6].mean())/9000 if t[-1]>14000 else 0
        print(f,'E %.7g I %.7g Qwidth %.6g E50width %.6g E200width %.6g P %.6g late %.6g bal %.3g'%(y[0,4],y[0,8],np.ptp(lo[:,-1]),np.ptp(lo[:,1]),np.ptp(lo[:,3]),P,late,np.ptp(y[:,4]+y[:,7])))
