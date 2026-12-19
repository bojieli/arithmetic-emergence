from pathlib import Path
exec(Path('cross.py').read_text().split('def run')[0])
exec(source.split('    if sign<0 and name.startswith')[0]+'''
    z=np.linalg.eigh((eff+eff.T)/2)[1][:,0]
    v=(X@eff@z).reshape(L,2*n+1,k)@C.T/r[:,None,None]
    v[:,1:]/=np.sqrt(2)
    return v
''')
native=dense
dense=lambda k:P@native(k)@P.T if k%5==0 else native(k)
f='alt_mixed_1000_4.npz'
d=np.load(f);r=d['r'];w=float(d['w'])
A=d['A'][:,:,mixed.lookup];A[:,0]-=1
def fields(H):
 s=np.arange(4002)*.25
 a=CubicSpline(np.r_[-r[:3][::-1],r],np.concatenate([H[:3][::-1],H]))(s.clip(max=r[-1]))
 a[:,3:]*=np.cos(np.clip((s-200)/80,0,1)*np.pi/2)[:,None,None]**2
 x=np.zeros((2,len(s),25,5))
 x[0]+=a[:,0,:,None]
 for j in range(1,5):
  u=2*(a[:,2*j-1,:,None]+1j*a[:,2*j,:,None])*np.exp(4j*np.pi*j*np.arange(5)/5)
  x[0]+=u.real;x[1]+=j*w*u.imag
 return x
v=fields(setup(f,-1))
v*=1e-5/np.max(np.hypot(v[0],v[1]/w))
v.tofile('pert.bin')
x=fields(A)
x.tofile('base.bin')
(x+v).tofile('finite.bin')
code=Path('../../round470/native-stability/mixed/odd.cpp').read_text()
code=code.replace('row r,ir','row meanx[25],meanv[25],gz[25],dgz[25];\nrow r,ir')
p=code.index(' for(int c=0;c<M;c++){auto d=nn[c];')
code=code[:p]+"""
 for(int c=0;c<25;c++)for(int k=1;k<=n;k++){
 double s=0,t=0;
 for(int z=0;z<5;z++){s+=b[5*c+z][k];t+=db[5*c+z][k];}
 meanx[c][k]=s/80;meanv[c][k]=t/40;}
 for(int c=0;c<25;c++){
 int q[8],j=0;
 for(int l:{1,-1,2,-2}){q[j++]=id(c/5+l,c%5,0)/5;q[j++]=id(c/5,c%5+l,0)/5;}
 for(int k=1;k<=n;k++){
 double s=0,t=0;for(int l=0;l<4;l++){s+=meanx[q[l]][k]-meanx[q[l+4]][k];t+=meanv[q[l]][k]-meanv[q[l+4]][k];}
 gz[c][k]=s;dgz[c][k]=t;}}
"""+code[p:]
code=code.replace(' g[c][i]=-',' z+=gz[c/5][i];dz+=dgz[c/5][i];\n g[c][i]=-').replace('2/dt','20/dt')
Path('tangent.cpp').write_text(code)
