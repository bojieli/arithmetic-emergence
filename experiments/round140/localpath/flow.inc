 // The only receiver input at launch is the specified source position Y=0.
 double xpos=-30*c*wave/hypot(omega,c*wave);
 const int reach=20*d, wide=reach-10;
 using Slice=array<Z,25>;
 vector<Slice>A(2*reach+1);
 vector<double>weight(2*reach+1);
 for(int i=-wide;i<=wide;i++)weight[reach+i]=.5+.5*cos((tau/2)*i/wide);
 double vmax=-1e20,vmin=1e20,check=0,qmin=1e20,last=0;
 auto advance=[&](int n,double gn){
    int loc=B+lround(xpos/dt);
    if(loc-reach<range||loc+reach>=range+L)abort();
    double Qw=0,div=0,current=0;
    for(int j=-wide-5;j<=wide+5;j++){
        int i=loc+j,t=j+reach;
        for(int xy=0;xy<25;xy++){
           Z a{},z{};
           for(int k=0;k<5;k++){a+=h2[k]*u[i][xy*5+k];z+=h2[k]*p[i][xy*5+k];}
           A[t][xy]=a; Qw-=weight[t]*imag(conj(a)*z);
        }
    }
    for(int j=-wide-5;j<=wide;j++){
       int i=loc+j,t=j+reach;
       for(int jump:{1,4,5}){
          double w=weight[t],b=weight[t+jump];
          if(!w&&!b)continue;
          double J=0;
          for(int xy=0;xy<25;xy++){
             double f=jump==5?h:(jump==1?k:0)-(jump==1?.8:.2)*k*gam*(bs[i][xy]+bs[i+jump][xy]);
             J+=f*imag(conj(A[t][xy])*A[t+jump][xy]);
          }
          J*=gn*gn/(e*e);div+=(b-w)*J;current+=(w+b)*.5*jump*dt*J;
       }
    }
    if(!(Qw>0))abort();
    qmin=min(qmin,Qw);
    last=current/Qw;
    vmax=max(vmax,last/c);vmin=min(vmin,last/c);
    auto verify=[&,loc,Qw,div,n](){
       double q=0;
       for(int j=-wide;j<=wide;j++)for(int xy=0;xy<25;xy++){
          Z z{};
          for(int k=0;k<5;k++)z+=h2[k]*p[loc+j][xy*5+k];
          q-=weight[reach+j]*imag(conj(A[reach+j][xy])*z);
       }
       check=max(check,abs(q-Qw-dt*(n?1:.5)*div)/Qw);
    };
    xpos+=dt*last;
    return verify;
 };
