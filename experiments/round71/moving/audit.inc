if(sweep==3){
  int k=atoi(argv[7]);
  vector<int> src;
  vector<vector<int>> dst;
  for(int i=0;i<N;i++)if(mask[i])src.push_back(i);
  int M=2*src.size();
  for(int t:stops){
    vector<int> a;
    for(int i=0;i<N;i++)if(abs(remainder(i*dt-center[t],L))<=5)a.push_back(i);
    dst.push_back(a);
  }
  for(int j=0;j<M;j++){
    V h(N),b(N),nxt(N);
    (j%2?b:h)[src[j/2]]=1;
    int s=0;
    for(int t=0;t<nt;t++){
        auto r=diag.data()+(size_t)t*N;
        for(int i=0;i<N;i++){
          b[i]+=dt*(.25*(h[(i+N-1)%N]+h[(i+1)%N])+D*(h[(i+N-5)%N]+h[(i+5)%N])+(r[i]-lam[k])*h[i]);nxt[i]=h[i]+dt*b[i];
        }
        h.swap(nxt);
        if(t+1==stops[s]){
          cout<<"B "<<s<<" "<<j;
          for(int i:dst[s])cout<<" "<<h[i]<<" "<<b[i];
          cout<<"\n";s++;
        }
    }
  }
  return 0;
}
if(sweep==4){
  V g(150),mode(150),h(N),b(N);
  for(double& x:g)cin>>x;for(double& x:mode)cin>>x;
  for(int i=0;i<N;i++)if(mask[i])cin>>h[i]>>b[i];
  double eps=atof(argv[8]);V X(150*N),P=X;
  for(int a=0;a<150;a++)for(int i=0;i<N;i++){
    X[a*N+i]=g[a]*ini[i]+eps*mode[a]*h[i];
    P[a*N+i]=g[a]*prior[i]+eps*mode[a]*(h[i]-dt*b[i]);
  }
  int s=0;
  for(int t=0;t<nt;t++){
    for(int a=0;a<150;a++){
        auto x=X.data()+a*N,p=P.data()+a*N;
        auto l=X.data()+(a+149)%150*N, r=X.data()+(a+1)%150*N;
        auto l5=X.data()+(a+145)%150*N,r5=X.data()+(a+5)%150*N;
        for(int i=0;i<N;i++){
           double u=x[i];
           p[i]=2*u-p[i]+dt*dt*(.25*(x[(i+N-1)%N]+x[(i+1)%N]+l[i]+r[i]-4*u)+D*(x[(i+N-5)%N]+x[(i+5)%N]-2*u)+l5[i]+r5[i]-2*u+u*(.1*log(max(floorv,u*u))-1));
        }
    }
    P.swap(X);
    if(t+1==stops[s]){
        cout<<"V "<<s;
        for(int i=0;i<N;i++)if(abs(remainder(i*dt-center[t+1],L))<=5){
           double z=0,w=0;
           for(int a=0;a<150;a++){
             z+=mode[a]*X[a*N+i];w+=mode[a]*(X[a*N+i]-P[a*N+i])/dt;
           }
           cout<<" "<<z/eps<<" "<<w/eps;
        }
        cout<<"\n";s++;
    }
  }
  return 0;
}
