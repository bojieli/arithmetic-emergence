int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 Config c;int id;double gam;
 while(cin>>id>>gam>>c.m>>c.n>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b){
  for(double &v:c.cell)cin>>v;
  if(5LL*c.m*c.m*c.n>2147483200||c.m%10||c.n%10||c.r!=-1)return 3;
  int N=5*c.m*c.m*c.n,nb=(c.m*c.m+255)/256;
  Row *part,*out;double *u,*p,*B,*lap,*SW,*M;double2*sig;
  for(double**d:{&u,&p,&lap,&SW})OK(cudaMalloc(d,8ULL*N));
  OK(cudaMalloc(&M,8ULL*(N/5)));OK(cudaMalloc(&B,8ULL*(c.steps+3)));
  OK(cudaMalloc(&part,sizeof(Row)*nb*c.n));OK(cudaMalloc(&out,sizeof(Row)*c.n));
  OK(cudaMalloc(&sig,sizeof(double2)*c.n));
  vacuum<<<1,1>>>(B,c.steps);
  init<<<(N/5+255)/256,256>>>(c,u,p);
  vector<Row> y(c.n),R(c.n);vector<double2> z(c.n);
  for(int t=0;t<=c.steps;t++){
   prepare<<<(N+255)/256,256>>>(c,u,lap);
   if(t<=128||t%8==0||t==c.steps){
    counter_moments<<<dim3(nb,c.n),256>>>(c,u,p,part);
    collapse<<<c.n,256>>>(part,out,nb);
    OK(cudaMemcpy(R.data(),out,sizeof(Row)*c.n,cudaMemcpyDeviceToHost));
    observe<<<(c.n+255)/256,256>>>(c,u,p,B,t,sig);
    neutral<<<dim3(nb,c.n),256>>>(c,u,lap,B,t,part);
    join<<<c.n,256>>>(part,out,nb);
    OK(cudaMemcpy(y.data(),out,sizeof(Row)*c.n,cudaMemcpyDeviceToHost));
    OK(cudaMemcpy(z.data(),sig,sizeof(double2)*c.n,cudaMemcpyDeviceToHost));
    double ss=0,cc=0;Row moments={},neutralrow={};
    for(int w=0;w<c.n;w++){
     ss+=sin(2*pi*w/c.n)*R[w].f[0];cc+=cos(2*pi*w/c.n)*R[w].f[0];
     for(int k=0;k<5;k++)moments.f[k]+=R[w].f[k];
     for(int k=0;k<8;k++)neutralrow.f[k]=k<4?neutralrow.f[k]+y[w].f[k]:max(neutralrow.f[k],y[w].f[k]);
    }
    if(!isfinite(moments.f[0])||!isfinite(moments.f[1])||!isfinite(neutralrow.f[1])){
      cout<<"failed "<<id<<" "<<t<<endl;break;
    }
    double center=c.n*atan2(ss,cc)/(2*pi),action=0.,local=0.;
    moments.f[3]=0.;
    for(int w=0;w<c.n;w++){
     double d=.2*remainder(w-center,double(c.n));
     if(abs(d)<=2*c.width+1.e-10)moments.f[3]+=R[w].f[3];
     action+=R[w].f[6];if(abs(d)<=2*c.width+1.e-10)local+=R[w].f[7];
     moments.f[5]+=d*d*R[w].f[0];
     if(abs(d)<=c.width+1.e-10)moments.f[7]+=R[w].f[5];
    }
    moments.f[6]=hypot(ss,cc);
    double re=0,im=0;int m=floor(center);double f=center-m;
    for(int j=-1;j<=2;j++){
     double h=1;for(int k=-1;k<=2;k++)if(k!=j)h*=(f-k)/(j-k);
     auto q=z[(m+j+c.n)%c.n];re+=q.x*h;im+=q.y*h;
    }
    cout<<id<<" "<<t<<" "<<.2*center<<" "<<re<<" "<<im;
    for(int k=0;k<8;k++)cout<<" "<<moments.f[k]*.008;
    cout<<" "<<action*.008<<" "<<local*.008;
    for(int k=0;k<8;k++)cout<<" "<<neutralrow.f[k]/(k<4?(N/5):1);
    cout<<endl;
    if(neutralrow.f[5]>1.e6)break;
   }
   if(t==c.steps)break;
   fields<<<(N/5+255)/256,256>>>(c,u,p,lap,SW,M,gam);
   if(gam!=0.)finish<<<(N+255)/256,256>>>(c,p,SW,M,gam);
   swap(u,p);
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());
  cerr<<id<<" completed"<<endl;cout.flush();
  for(double*v:{u,p,B,lap,SW,M})OK(cudaFree(v));
  OK(cudaFree(part));OK(cudaFree(out));OK(cudaFree(sig));
 }
}
