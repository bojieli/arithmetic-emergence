double osc(int t){return (t+4)%4==0||(t+4)%4==3?1.:1+.04*(.2*log(84.79318771573914)-.8);}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 1;
 int d,L,M,steps,spacing;double k,gamma,amp,s,mu,alpha,c2,linear,nom,drift,origin,sx0,mx0;
 if(!(cin>>d>>L>>M>>k>>gamma>>steps>>spacing>>amp>>s>>mu>>alpha>>c2>>linear>>nom>>drift>>origin>>sx0>>mx0))return 1;
 int m=5*d*L;if(m%10||1LL*m*m*m>2000000000)return 2;
 int N=m*m*m;
 double e=1./d,h=.2*e,w=K*e*e;
 Config r{m,m,N,d,gamma,h,e,w,1+K-w,alpha};
 int blocks=(N+255)/256,nb=(m*m/25+7)/8;
 int side=40*d+1,nball=(side*side*side+255)/256;

 Z *u,*p,*S,*X,*W,*sensor;double *q,*prev,*R;Row*part,*out;int *bad,guard=steps+1;
 for(Z**x:{&u,&p,&S})OK(cudaMalloc(x,16ULL*N));
 for(double**x:{&q,&prev,&R}){OK(cudaMalloc(x,8ULL*N));OK(cudaMemset(*x,0,8ULL*N));}
 OK(cudaMemset(S,0,16ULL*N));
 for(Z**x:{&X,&W,&sensor})OK(cudaMalloc(x,16ULL*m));
 OK(cudaMalloc(&part,sizeof(Row)*max(nb*m,5*nball)));OK(cudaMalloc(&out,sizeof(Row)*m));
 OK(cudaMalloc(&bad,4));OK(cudaMemcpy(bad,&guard,4,cudaMemcpyHostToDevice));
 vector<Z> hx(m),hw(m),sig(m);
 for(int j=0;j<m;j++){
    double sx=0,sw=0,ax=0,bx=0,aw=0,bw=0;
    for(int a=-M;a<=M;a++){
      double z=2*pi*a/L;
      double x=exp(-.25*(z*z)/(sx0*sx0)),y=exp(-.25*(z-k)*(z-k)/(s*s));
      double lin=z*(j<=m/2?j:j-m)*h,ph=30*hypot(mx0,sqrt(c2)*z)+lin,phz=30*hypot(mu,sqrt(c2)*z)+lin;
      sx+=x;sw+=y;ax+=x*cos(ph);bx+=x*sin(ph);
      aw+=y*cos(phz+linear*z);bw+=y*sin(phz+linear*z);
    }
    hx[j]=Z{ax/sx,bx/sx};hw[j]=Z{amp*aw/sw,amp*bw/sw};
 }
 OK(cudaMemcpy(X,hx.data(),16ULL*m,cudaMemcpyHostToDevice));
 OK(cudaMemcpy(W,hw.data(),16ULL*m,cudaMemcpyHostToDevice));
 init<<<blocks,256>>>(r,u,X,W);previous<<<blocks,256>>>(r,u,p,bad);
 vector<Row> rows(m);
 for(int t=0;t<=steps;t++){
   if(gamma)prepare<<<blocks,256>>>(r,q,S);
   if(t%spacing==0||t==steps){
    OK(cudaMemcpy(&guard,bad,4,cudaMemcpyDeviceToHost));
    if(guard<=t){printf("STOP %d\n",guard);break;}
    double g=osc(t),gp=osc(t-1),time=h*t;
    profile<<<dim3(nb,m),256>>>(r,u,p,q,S,part,g,gp);
    sumrows<<<m,256>>>(part,out,nb);
    signal<<<(m+255)/256,256>>>(r,u,sensor,g);
    OK(cudaMemcpy(rows.data(),out,sizeof(Row)*m,cudaMemcpyDeviceToHost));
    OK(cudaMemcpy(sig.data(),sensor,16ULL*m,cudaMemcpyDeviceToHost));
    Row total={};double si=0,ci=0,sq=0,cq=0,sp=0,cp=0;
    for(int a=0;a<m;a++){
      double z=2*pi*a/m;
      si+=sin(z)*rows[a].y[0];ci+=cos(z)*rows[a].y[0];sq+=sin(z)*rows[a].y[1];cq+=cos(z)*rows[a].y[1];
      sp+=sin(z)*rows[a].y[6];cp+=cos(z)*rows[a].y[6];
      for(int j=0;j<F;j++)total.y[j]=j<F-2?total.y[j]+rows[a].y[j]:max(total.y[j],rows[a].y[j]);
    }
    double xi=atan2(si,ci)*L/(2*pi),xc=atan2(sq,cq)*L/(2*pi);
    double xp=atan2(sp,cp)*L/(2*pi);
    vector<double> loc={nom*(time-30),origin+drift*time,xc,xi,0.};
    int center[4];
    for(int j=0;j<4;j++)center[j]=(llround(loc[j]/h)%m+m)%m;
    int4 centers=make_int4(center[0],center[1],center[2],center[3]);
    ball<<<dim3(nball,5),256>>>(r,u,p,S,part,g,gp,centers,(llround(xp/h)%m+m)%m);
    sumrows<<<5,256>>>(part,out,nball);
    Row cavity[5];OK(cudaMemcpy(cavity,out,5*sizeof(Row),cudaMemcpyDeviceToHost));
    printf("D %d",t);
    for(int j=0;j<F;j++)printf(" %.17g",total.y[j]/(j<F-2?N:1));
    printf(" %.17g %.17g %.17g %.17g",xc,xi,hypot(sq,cq)/total.y[1],hypot(si,ci)/total.y[0]);
    for(auto z:loc){
      int j=floor(z/h);double f=z/h-j;
      Z a=sig[(j%m+m)%m],b=sig[((j+1)%m+m)%m];
      printf(" %.17g %.17g",(1-f)*a.x+f*b.x,(1-f)*a.y+f*b.y);
    }
    for(int j=0;j<4;j++)for(int i=0;i<4;i++)
      printf(" %.17g",cavity[j].y[i]/total.y[i==3?1:i]);
    int j=floor(xp/h);double frac=xp/h-j;
    Z a=sig[(j%m+m)%m],b=sig[((j+1)%m+m)%m];
    printf(" %.17g %.17g %.17g %.17g",xp,hypot(sp,cp)/total.y[6],(1-frac)*a.x+frac*b.x,(1-frac)*a.y+frac*b.y);
    for(int i=0;i<4;i++)printf(" %.17g",cavity[4].y[i]/total.y[i==3?1:i]);
    printf("\n");fflush(stdout);
   }
   if(t==steps)break;
   double f=.2*log(t%4==0||t%4==3?84.79318771573914:35.209983648649875)-.8;
   if(gamma){
    update<true><<<blocks,256>>>(r,f,t,u,p,q,prev,S,R,bad);
    finish<<<blocks,256>>>(r,t,R,prev,p,bad);
   }else update<false><<<blocks,256>>>(r,f,t,u,p,q,prev,S,R,bad);
   swap(u,p);swap(q,prev);
 }
 OK(cudaGetLastError());OK(cudaDeviceSynchronize());
}
