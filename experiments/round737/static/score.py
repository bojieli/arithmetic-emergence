from generator import *
def mctrl(n,cond,k):
 P,Q,_,_=prepare(n)
 y=b-b.mean()
 def lag(t):
    if cond:return (y@(Q[t]*Q[n-t].T)@y)/np.trace(Q[n])
    return ((1-t/n)*y@Q[t]@y+(t/n)*y@Q[n-t]@y)/N
 a=np.zeros(9);a[:3]=[np.mean(y**j)for j in (1,2,3)]
 a[3+2-k]=lag(1);a[6]=lag(2)
 return a
def adjusted(D,tr):
 # Train coefficients only on side 16 or smaller.
 n=D[:,0].astype(int);seed=D[:,1];cond=D[:,2].astype(int)
 k=np.where(tr,0,1)
 data=D[:,3:6].copy()
 for j in range(3):
    Z=D[:,6:15].copy() if j<2 else D[:,15:24].copy()
    for size in np.unique(n):
        for c in (0,1):
            idx=(n==size)&(cond==c)
            Z[idx]-=mctrl(size,c,int(j==2))
    for c in (0,1):
        test=(cond==c)&(n>16)
        mask=(n==16)&(cond==c)&tr
        coef=np.linalg.lstsq(np.column_stack((np.ones(len(Z[mask])),Z[mask])),D[mask,3+j],rcond=None)[0]
        data[test,j]-=Z[test]@coef[1:]
 return data
def metrics(data):
 v=data.mean(axis=0)**.5
 s=data.std(axis=0,ddof=1)/(2*v*np.sqrt(len(data)))
 d=np.column_stack((data[:,1]-data[:,0],data[:,2]-data[:,0]))
 return np.r_[v,s,d.mean(axis=0)/1.78,d.std(axis=0,ddof=1)/1.78/len(d)**.5]
def fmt(a):return ' '.join('%.9f'%v for v in a)
if __name__=='__main__':
 D=np.loadtxt('panel.txt');R=adjusted(D,np.ones(len(D),bool))
 for tag,d in [('raw',D[:,3:6]),('adj',R)]:
    print(tag,'speed aligned crossedX crossedY, SEs, differences vs aligned, SEs')
    for n in np.unique(D[:,0]):
        for c in (0,1):
           a=d[(D[:,0]==n)&(D[:,2]==c)]
           print(int(n),c,len(a),fmt(metrics(a)))
 for minN in [24,32,48]:
    for c in [0,1]:
       ix=(D[:,2]==c)&(D[:,0]>=minN)
       w=D[ix,0]**1.5
       for p in [0,1,2,3]:
           X=np.ones((len(w),1))
           if p:X=np.column_stack((X,(D[ix,0]/32)**-p))
           coeff=np.linalg.pinv(X*w[:,None])
           out=coeff@(R[ix]*w[:,None])
           e=R[ix]-X@out
           v=out[0]**.5
           se=np.sqrt(((coeff[0]*w)**2)@(e*e))/(2*v)
           print('fit',minN,c,p,fmt(np.r_[v,se]),'slopes',out[1]/(2*v) if p else '-')
 u=D[:,0]>=32
 print('pooled loop cubes',fmt(metrics(R[u&(D[:,2]==1)])))
 m=R[u&(D[:,2]==1)];z=R[u&(D[:,2]==0)]
 print('paired cut minus loop',fmt((z-m).mean(axis=0)/1.78),fmt((z-m).std(axis=0,ddof=1)/1.78/len(z)**.5))
