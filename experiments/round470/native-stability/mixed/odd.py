import numpy as np
d=np.load('unstable.npz')
q=np.stack([d['dX'],d['dP']])
assert q.shape==(2,4002,5,5,5)
parity=q[:,:,(-np.arange(5))%5,:,:][:,:,:,(-np.arange(5))%5,:]
print('even fraction',np.linalg.norm(parity+q)/np.linalg.norm(q)/2)
q=(q-parity)/2
q*=1e-5/np.max(np.hypot(q[0],q[1]/.394591845))
q.astype('d').tofile('pert.bin')
b=np.fromfile('m0.394591845_0.5_500.0_4_0.bin').reshape(q.shape)
(b+q).tofile('finite.bin')
s=open('tangent.cpp').read()
s=s.replace(' row',' row').replace(' cout<<"t ydiff', ''' if(seed==111){
 ifstream di("pert.bin",ios::binary);di.read((char*)pre,sizeof(pre));assert(di);
 for(int c=0;c<M;c++)for(int k=1;k<=n;k++){
 int rr=round(4*r[k]);dx1[c][k]=r[k]*pre[0][rr][c];dv[c][k]=r[k]*pre[1][rr][c];}}
 cout<<"t ydiff''')
s=s.replace('tangent reduced','tangent reduced odd_nl odd_tan').replace('double core=0,dp','double odd=0,dodd=0,core=0,dp').replace('int d=c+(c/5%5==4?-20:5);','int d=c+(c/5%5==4?-20:5);int l=id(-(c/25),-(c/5%5),c%5);').replace(' core+=pow',' odd+=pow(x[c][k]-x[l][k],2)+pow((v[c][k]-v[l][k])/.4,2); dodd+=pow(dx1[c][k]-dx1[l][k],2)+pow((dv[c][k]-dv[l][k])/.4,2);core+=pow').replace('<<endl;}','<<" "<<.5*sqrt(odd*h/M)<<" "<<.5*sqrt(dodd*h/M)<<endl;}')
open('odd.cpp','w').write(s)
