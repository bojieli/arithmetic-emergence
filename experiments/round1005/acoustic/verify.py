from cell import *
for k,l,r in intervals():
 a=np.loadtxt(k+'.txt',usecols=range(3,14),ndmin=2)
 h,A,B,D,aa,bb,s,ratio,vel,err,it=a.T
 assert np.all(D>0) and np.all(D<=h*h*A) and np.all(D>=h*h*A-h**4*B)
 assert np.all(err<1e-18) and np.all(np.diff(aa)>0)
 y=[s[h==w][0] for w in [.04,.02]]
 print(k,r-l,*y,A[0],B[0],'relative A,B error at smallest h',1-aa[-1]/A[0],1-bb[-1]/B[0])
print('M gap',gap)
rows=[]
for line in open('impulse.txt'):
 a=line.split()
 if a[1]!='4':continue
 if a[3]!='pred/obs':bulk=float(a[-1]);continue
 pred,obs,fac,err=map(float,a[-4:])
 rows.append([int(a[0]),int(a[2]),bulk,pred,obs,fac,err])
q=np.array(rows)
for select in [q[:,1]==2,q[:,1]>0]:
 x=q[select]
 print(x[:,:5])
 print('rms ppm unit bulk local',np.mean((np.stack([np.ones(len(x)),x[:,2],x[:,3]])-x[:,4])**2,axis=1)**.5*1e6)
