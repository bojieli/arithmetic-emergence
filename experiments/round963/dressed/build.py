from pathlib import Path
base=Path('../../round955/cadence')
s=(base/'wave.cpp').read_text()
s=s[:s.index('   for(int d=0;d<n;d++){')]+'''   for(int d=0;d<n;d+=2){
    Row &Y=fields[2+j*n+d], &Z=fields[3+j*n+d];
    V &B=inc[d], &C=inc[d+1], &MC=minc[d+1];
    if(obs){
     for(int k=0;k<N;k++)fwrite(&B[k*L],8,1,stdout);
     for(int k=0;k<N;k++){double z=C[k*L]-B[k*L];fwrite(&z,8,1,stdout);}
    }
    static V H(N*L),g(N*L),T(N*L);
    for(int i=0;i<N*L;i++){
     double r=f[i]+Y.f[i]+B[i];
     H[i]=1+r;u[i]=r*(2+r);
    }
    graph(u,g);
    for(int i=0;i<N*L;i++){
     T[i]=Z.f[i]+C[i]-B[i];u[i]=H[i]*T[i];
    }
    graph(u,v);
    for(int i=0;i<N*L;i++)s[i]=.5*g[i]*T[i]+H[i]*v[i]-MC[i];
    Z.step(s,t);
    for(int i=0;i<N*L;i++)s[i]=.5*(g[i]*H[i]-(1+f[i])*m[i]);
    Y.step(s,t);
   }
'''+s[s.index('   for(int i=0;i<N*L;i++)s[i]=.5*(1+f[i])*m[i];'):]
Path('wave.cpp').write_text(s)
s=(base/'wave.py').read_text().split('def age')[0]
s+='''def age(a,b,y):
 a,b,y=map(mode,[a,b,y])
 ip=lambda a,b:np.sum(a[:-1].conj()*b[1:],axis=1)
 def phase(w):return np.r_[0,np.cumsum(np.angle(ip(w,w)))]
 ref=CubicSpline(phase(a),t)
 ph=phase(b)
 dp=np.r_[0,np.cumsum(np.imag((ip(b,y)+ip(y,b))/ip(b,b)))]
 return np.stack([ref(ph)-t,dp*ref(ph,1)])
R=np.array([age(A[:,i//n],A[:,i//n]+Y[:,i],Y[:,i+1]) for i in range(0,2*n,2)]).reshape(2,len(dist),2,-1)
assert np.isfinite(R).all()
np.savez(k+f'_{h}_{dt}.npz',D=dist,R=R)
'''
Path('wave.py').write_text(s)
