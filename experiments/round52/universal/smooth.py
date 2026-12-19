from pathlib import Path
src=Path('pair.cu').read_text()
src=src.replace('struct Grid',r'''
__constant__ double profile[1024];
double eigen(int D,int N,vector<double>& v){
 double k=(D/5.)*(D/5.);
 v.resize(N+1);
 for(int i=0;i<=N;i++)v[i]=exp(-.05*i*i/(D*D));
 vector<double> a(v);
 auto at=[&](int i){return v[abs(i)>N?2*N-abs(i):abs(i)];};
 for(int iter=0;iter<40000;iter++){
    for(int i=0;i<=N;i++){
       double x=v[i],lap=k*(at(i-5)+at(i+5)-2*x)+.25*(at(i-1)+at(i+1)-2*x);
       a[i]=lap+.2*x*log(x);
    }
    double gap=0.;for(int i=0;i<=N;i++)gap=max(gap,fabs(a[i]-v[i]*a[0]));
    if(gap<1e-13){
        fprintf(stderr,"D %d max residual %.13g lambda %.15g\n",D,gap,-a[0]);
        return -a[0];
    }
    double step=.15/(k+1.),norm=1.+step*a[0];
    for(int i=0;i<=N;i++)v[i]=max(1.e-280,(v[i]+step*a[i])/norm);
 }
 exit(7);
}
struct Grid''')
src=src.replace(' u[i]=p[i]=(r1<=c?left*exp(-r1*.05):0.)+(r2<=c?right*exp(-r2*.05):0.);',r'''
 int n=g.L,limit=(d/2-1)*g.D;
 u[i]=p[i]=profile[abs(x)]*profile[abs(y)]*((abs(z)<=limit?left*profile[n+abs(z)]:0.)+(abs(b)<=limit?right*profile[n+abs(b)]:0.));''').replace('    if(!type && d!=dists[0])continue;','').replace('   if(!type && d!=dists[0])continue;','')
src=src.replace(' double *u,*p;Sample *out;',r'''
 vector<double> v,w;
 auto lv=eigen(D,L-1,v),lw=eigen(D,W/2,w);
 v.insert(v.end(),w.begin(),w.end());
 if(v.size()>1024)exit(8);
 CK(cudaMemcpyToSymbol(profile,v.data(),8*v.size()));
 for(int d:dists)fprintf(stderr,"peak_at_cut %d %d %.16g\n",D,d,w[(d/2-1)*D]);
 double *u,*p;Sample *out;''').replace('double profile[1024]','double profile[2048]').replace('v.size()>1024','v.size()>2048')
src=src[:src.index(' if(argc==1)')]+''' experiment(64,200,5,0,{20,26,32,40,50,60});
 experiment(64,200,10,0,{20,32,60});
}
'''
print(src)
