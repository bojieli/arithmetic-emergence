 vector<double> W{1};
 for(int k=0;k<18;k++){
  vector<double> v(W.size()+4);
  for(int i=0;i<W.size();i++)for(int j=0;j<5;j++)v[i+j]+=.2*W[i];
  W.swap(v);
 }
 double normW=0;for(int j=-80;j<80;j++)normW+=pow(cos(tau*j/320.),16);
 for(double &x:W)x*=normW;
 auto read=[&](int tick){
  double Q=0,M=0,E=0;
  int imax=0;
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
   Q+=l;M+=(j-L/2)*l;E+=norm(amp);
  }
  int cen=L/2+lround(M/Q);
  cout<<setprecision(17)<<tick*dt<<" "<<peak<<" "<<Q<<" "<<M/Q*dt<<" "<<(imax-L/2)*dt;
  for(int i:{L/2,cen}){
   double z=0,x=0;
   for(int s=-160;s<=160;s++){z+=rho[i+s];x+=norm(R[i+s]);}
   cout<<" "<<z/Q<<" "<<x/E;
  }
  for(int sel:{0,1}){
   int mid=L/2,slot=sel*atoi(argv[22]);
   Z I{},V{},A{},D1{};double y=0;
   for(int i=-36;i<=36;i++){
    double h=W[i+36];Z v=polar(h,-delta*mod((1+slot)*i));
    I+=v*norm(R[mid+i]);V+=v*U[mid+i];A+=polar(h,-delta*mod(2*slot*i))*D[mid+i];D1+=polar(h,-delta*mod((1+3*slot)*i))*D[mid+i];y+=h*norm(R[mid+i]);
   }
   V*=.01/d;A*=.005/d;D1*=.005/d;
   for(Z u:{I*dt,V,A,D1})cout<<" "<<real(u)<<" "<<imag(u);
   cout<<" "<<y*dt;
  }
  cout<<endl;
 };
 nt=atoi(argv[19]);
