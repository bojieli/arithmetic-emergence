int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 const int m=20,V=m*m*m,N=V*5,nb=(V+255)/256;
 double *u,*p,*p0,*src,*a,*b,*T;
 for(double**q:{&u,&p,&p0,&a,&T})OK(cudaMalloc(q,N*8ULL));
 OK(cudaMalloc(&src,V*8ULL));OK(cudaMalloc(&b,V*8ULL));OK(cudaMemset(src,0,V*8ULL));
 vector<double> host(N),out(N),base(N),s(V);
 for(int i=0;i<N;i++){
  int j=i/5,x=j%m,y=j/m%m,w=j/(m*m),k=i%5;
  int a=(13*x*y+17*w*x+29*y*w+7*x+11*y+9*w+71*k+5*k*x+3*k*y*w)%251;
  host[i]=((x+y+w)%2?-84.:84.)+(a-125)/32.;
 }
 for(double*t:{u,p,p0})OK(cudaMemcpy(t,host.data(),N*8ULL,cudaMemcpyHostToDevice));
 prepare<<<nb,256>>>(m,.001,u,src,b,T,a);
 advance_coupled<<<nb,256>>>(m,.001,u,p,b,T,a);
 evolve<false><<<(N+255)/256,256>>>(m,m,u,p0,src,0,nullptr);
 OK(cudaMemcpy(out.data(),p,N*8ULL,cudaMemcpyDeviceToHost));
 OK(cudaMemcpy(base.data(),p0,N*8ULL,cudaMemcpyDeviceToHost));
 OK(cudaMemcpy(s.data(),b,V*8ULL,cudaMemcpyDeviceToHost));
 cout<<setprecision(17);
 for(int j=0;j<V;j++){
  cout<<j<<" "<<s[j];
  for(int k=0;k<5;k++)cout<<" "<<(out[5*j+k]-base[5*j+k])/.00004;
  cout<<"\n";
 }
 OK(cudaDeviceSynchronize());OK(cudaGetLastError());
 for(double*t:{u,p,p0,a,T,src,b})OK(cudaFree(t));
}
