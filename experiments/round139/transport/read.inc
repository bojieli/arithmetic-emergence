 Z h1[5],h2[5];
 for(int i=0;i<5;i++){h1[i]=polar(.4,-delta*i);h2[i]=polar(.4,-2*delta*i);}
 vector<double> U(L),rho(L);
 vector<Z> D(L),R(L);
 auto read=[&](int tick){
  double Q=0,M=0,neg=0,W=0;int imax=0;
  for(int j=0;j<L;j++){
   int w=range+j,t=mod(w-B);Z amp{},f{};double neu=0,l=0;
   for(int xy=0;xy<25;xy++){
    Z a{},b{};
    for(int z=0;z<5;z++){
     int i=xy*5+z;double x=u[w][i];neu+=x;f+=x*h1[z];
     a+=x*h2[z];b+=p[w][i]*h2[z];
     amp+=x*conj(psi[ii(i,t)])*(10/norm2);
    }
    l-=imag(conj(a)*b);
   }
   D[j]=f/25.;U[j]=neu/125.;R[j]=amp;rho[j]=l;
   if(norm(R[j])>norm(R[imax]))imax=j;
   Q+=l;M+=(j-L/2)*l;neg+=max(0.,-l);W+=norm(amp);
  }
  double center=L/2+M/Q;
  auto obs=[&](int loc,int rad){
   Z A{},B1{},V{};
   int m=5*d*rad;
   for(int j=-m;j<m;j++){
    double h=pow(cos(tau*j/(4*m)),16);Z hk=polar(h,-delta*mod(j));
    int i=(j+loc+L)%L;
    A+=h*D[i];B1+=hk*D[i];V+=hk*U[i];
   }
   Z v=V*A*conj(B1);int ans=(3*int(round(arg(v*v)/delta))+10)%5;
   return min(abs(A),abs(B1))*.005/d>1e-6&&abs(V)*.01/d>1e-12?ans:5;
  };
  int loc=lround(center),ix=floor(center);double frac=center-ix;
  Z v=(1-frac)*R[ix]+frac*R[ix+1];double enclosed=0,share=0;
  for(int j=-20*d;j<=20*d;j++){enclosed+=rho[(loc+j+L)%L];share+=norm(R[(loc+j+L)%L]);}
  cout<<setprecision(17)<<tick*dt<<" "<<peak<<" "<<Q<<" "<<neg/Q<<" "<<dt*M/Q<<" "<<(imax-L/2)*dt<<" "<<enclosed/Q<<" "<<share/W<<" "<<arg(v)<<" "<<abs(v);
  for(int i:{loc,imax,L/2})for(int r:{1,2,4})cout<<" "<<obs(i,r);
  cout<<endl;
 };
