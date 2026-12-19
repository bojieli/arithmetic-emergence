int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 Config c;int id;
 while(cin>>id>>c.m>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b>>c.ramp>>c.hold>>c.bg>>c.j>>c.bx>>c.bw){
  c.n=c.m;
  for(double &x:c.cell)cin>>x;
  int n=c.n,m=n/2+1,L=m*m*m,N=5*n*n*n,nb=(n*n+255)/256;
  Row *part,*out;double *u,*p,*src,*bu,*bp,*bs;double2 *track,*sig;
  for(double** t:{&u,&p})OK(cudaMalloc(t,8ULL*N));
  OK(cudaMalloc(&src,8ULL*(N/5)));
  for(double** t:{&bu,&bp,&bs})OK(cudaMalloc(t,8ULL*L));
  OK(cudaMalloc(&part,sizeof(Row)*nb*n));OK(cudaMalloc(&out,sizeof(Row)*n));
  OK(cudaMalloc(&track,sizeof(double2)*n*(1+c.steps/8)));OK(cudaMalloc(&sig,sizeof(double2)*n));
  double norm=0.;
  for(int x=-40;x<=40;x++)for(int y=-40;y<=40;y++)for(int z=-40;z<=40;z++){
   double q=.04*(x*x+y*y+z*z);if(q<=64)norm+=.008*exp(-q/5.12);
  }
  start<<<(L+255)/256,256>>>(n,c.bg,c.j,norm,bu,bp,bs);
  for(int t=-c.ramp-c.hold;t<c.steps+8;t++){
   double level=t< -c.hold?.5-.5*cos(pi*(t+c.ramp+c.hold)/c.ramp):1.;
   if(t==0)init<<<(N/5+255)/256,256>>>(c,u,p,bu,bp,bs,src);
   if(t>=0)logbg<<<(n+255)/256,256>>>(c,bu,track,t);
   relax<<<(L+255)/256,256>>>(n,bu,bp,bs,level);swap(bu,bp);
  }
  vector<Row> y(n);vector<double2> z(n),info(n*(1+c.steps/8));
  OK(cudaMemcpy(info.data(),track,sizeof(double2)*info.size(),cudaMemcpyDeviceToHost));
  for(int t=0;t<=c.steps;t++){
   if(t%8==0){
    harmonic<<<dim3(nb,n),256>>>(c,u,p,part,src);
    collapse<<<n,256>>>(part,out,nb);
    observe<<<(n+255)/256,256>>>(c,u,p,nullptr,t,sig);
    OK(cudaMemcpy(y.data(),out,sizeof(Row)*n,cudaMemcpyDeviceToHost));
    OK(cudaMemcpy(z.data(),sig,sizeof(double2)*n,cudaMemcpyDeviceToHost));
    Row total={};double re[2]={},im[2]={};
    for(int w=0;w<n;w++){
     for(int j=0;j<10;j++)total.f[j]+=y[w].f[j];
     for(int b=0;b<2;b++){re[b]+=y[w].f[b]*cos(2*pi*w/n);im[b]+=y[w].f[b]*sin(2*pi*w/n);}
    }
    int w0=round(t*c.v);
    cout<<id<<" "<<t<<" "<<w0;
    for(int b=0;b<2;b++){
     double d=total.f[b];
     cout<<" "<<d*.008;
     for(int j=0;j<2;j++){
      int a=2+4*b+2*j;
      cout<<" "<<dt*n*atan2(total.f[a+1],total.f[a])/(2*pi);
     }
     cout<<" "<<dt*n*atan2(im[b],re[b])/(2*pi);
    }
    for(int j=-12;j<=12;j++){
     int w=(w0+j+n)%n;auto a=z[w],b=info[n*(t/8)+w];
     cout<<" "<<a.x<<" "<<a.y<<" "<<b.x<<" "<<b.y;
    }
    cout<<"\n";
   }
   if(t<c.steps){
    evolve<false><<<(N+255)/256,256>>>(c.m,c.n,u,p,src,t,nullptr);swap(u,p);
   }
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());cerr<<id<<" completed\n";cout.flush();
  for(double*t:{u,p,src,bu,bp,bs})OK(cudaFree(t));
  OK(cudaFree(part));OK(cudaFree(out));OK(cudaFree(sig));OK(cudaFree(track));
 }
}
