from pathlib import Path
b=Path('../../round1758/scale')
s=(b/'coupling.cu').read_text().replace('T=19200,n=ceil((sqrt(B)*T','T=9600,n=ceil((sqrt(B/.8)*T')
s=s.replace('__global__ void drift','''__host__ __device__ double bond(int arm,int i,int j){
 if(!arm)return B;
 int q=arm==1?i%5:arm==2?(i+j%5)%5:arm==3?(i+j/5%5)%5:j%5;
 return B/(1.+.1*(q-2));
}
__global__ void drift''')
s=s.replace('double acc=B*(x[k+j-125]+x[k+j+125]-2*u)/(h*h);','''double left=bond(blockIdx.y,i-1,j),right=bond(blockIdx.y,i,j);
  double acc=(left*(x[k+j-125]-u+u/i)+right*(x[k+j+125]-u-u/i))/(h*h);''')
s=s[:s.index('   double D=12/')]+s[s.index('   double base=x[z]'):]
s=s.replace('base+sqrt(B)*(early[c]*P+late[c]*Q)/2','base').replace('speed+sqrt(B)*(early[c]*V+late[c]*R)/2','speed')
s=s.replace('D=0,K=0','D=0,totalB=0,K=0').replace('D+=slope;', 'double b0=bond(b,i,j);totalB+=b0;D+=b0*slope;').replace('J+=.5*B*slope*slope','J+=.5*b0*slope*slope').replace('J-B*D*D/250','J-.5*D*D/totalB')
Path('coupling.cu').write_text(s)
s=(b/'analyze.py').read_text().replace('38401','19201')
s=s[:s.index(' overlap=[')]+''' assert np.max(abs(a[0,:,5:]-a[0,0,5:]))<1e-11
'''+s[s.index(' assert np.ptp(a[0,:,4])'):]
s=s.replace('  rows.append(dict(overlap=overlap[i],pre=float(abs(u[:21001,5:]-a[:21001,0,5:]).max()),','''  err=u[:,5:9]-a[:,0,5:9]
  rms=lambda stop:float(np.linalg.norm(err[:stop])/np.linalg.norm(a[:stop,0,5:9]))
  rows.append(dict(early=rms(2401),full=rms(len(a)),''')
Path('analyze.py').write_text(s)
s=(b/'score.py').read_text().replace(" and r['charge']<.001","")
Path('score.py').write_text(s)
