from pathlib import Path
s=Path('core.cu').read_text()
x=s[s.index('     E[j]=W[j]=0;'):s.index('     ep+=phase[j]')].replace('for(int a:{1,-1})','for(int a=1;a>=-1;a-=2)').replace('log(max(','log(fmax(')
kernel='''__global__ void diagnostic(const double *X,const double *Z0,const double *Y,double *E,double *W,int n,int m,double dt,double k,double g){
 int j=blockIdx.x*blockDim.x+threadIdx.x;
 if(j*m>=n)return;
'''+x+'}\n'
s=s[:s.index('    CK(cudaMemcpy(X.data()')]+'''    diagnostic<<<(N+127)/128,128>>>(x,tmp,z,de,dw,n,m,dt,k,g);
    CK(cudaMemcpy(E.data(),de,N*8,cudaMemcpyDeviceToHost));
    CK(cudaMemcpy(W.data(),dw,N*8,cudaMemcpyDeviceToHost));
    Z ep{},wp{};double e=0,w=0;
    for(int j=0;j<N;j++){
'''+s[s.index('     ep+=phase[j]'):]
s=s.replace('int main(){',kernel+'int main(){').replace('double *x,*z,*tmp;', 'double *x,*z,*tmp,*de,*dw;CK(cudaMalloc(&de,N*8));CK(cudaMalloc(&dw,N*8));').replace('CK(cudaFree(tmp));','CK(cudaFree(tmp));CK(cudaFree(de));CK(cudaFree(dw));')
s=s.replace('     int j=((j0+b)*stride+N)%N;', '''     int j=((j0+b)*stride+N)%N;
     CK(cudaMemcpy(X.data()+j*m,x+j*m,40,cudaMemcpyDeviceToHost));
     CK(cudaMemcpy(Y.data()+j*m,z+j*m,40,cudaMemcpyDeviceToHost));
     CK(cudaMemcpy(Z0.data()+j*m,tmp+j*m,40,cudaMemcpyDeviceToHost));''')
s=s.replace('double v,eps;', 'double v,eps,peak;').replace('%lf%lf",&m','%lf%lf%lf",&m').replace('&v,&eps)==7','&v,&eps,&peak)==8')
s=s.replace('Q=cos(angle)+z','Q=peak*cos(angle)+z').replace('P=-sqrt(1.1)*sin(angle)','P=-peak*sqrt(1.1)*sin(angle)')
s=s.replace('    ce=cw=0;', '''    double localW=0,localWM=0;
    for(int j=0;j<N;j++){
     double r=remainder(coord(j)-center,L);
     if(abs(r)<=12){localW+=W[j];localWM+=W[j]*r;}
    }
    ce=cw=0;''')
s=s.replace('%.15g\\n",m,S,d,L,T,v,eps','%.15g %.15g %.15g %.15g\\n",m,S,d,L,T,v,eps').replace('farmoment/fmax(farE,1e-100));','farmoment/fmax(farE,1e-100),peak,localWM/localW,localW/w);')
Path('amplitude.cu').write_text(s)
for name,T in [('early',40),('late',240),('pilot',40)]:
 with open(name+'.in','w') as f:
  for L in [160,640]:
   for s in [8,16]:
    for m in [5,25]:
     for amp in [.8,1,1.2]:
      for k in [20,20.32,20.58,20.76,20.9]:
       if name=='pilot':
        if L==160 and amp==1 and k==20:print(m,s,5*s,L,T,20.92,.01,1,file=f)
       else:print(m,s,5*s,L,T,k,.01,amp,file=f)
