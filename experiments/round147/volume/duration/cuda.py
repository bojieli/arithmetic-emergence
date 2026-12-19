from pathlib import Path
s=Path('../positive/clock.cu').read_text()
s=s.replace('Z*workspace,Z*dest){','Z*workspace,Z*dest,Z*position){')
s=s.replace('vector<T> X(n),A(n),modes(n*n*n*5);','''vector<T> X(n),A(n),modes(n*n*n*5),displacement(n*n*n*5),spectrum(M*M+1);
 int matched;double gap;
 cin>>matched>>gap;
 for(auto& v:spectrum){double x,y;cin>>x>>y;v=T(x,y);}
 if(!cin)exit(10);''')
s=s.replace('T base=X[i]*X[j]*A[w]*rho;','''int rad=(i-M)*(i-M)+(j-M)*(j-M)+(w-M)*(w-M);
      T phi=rad>M*M?T{}:spectrum[rad];
      if(matched)phi*=polar(1.,34.35*(acos(.5*(p+d))/(4*h)-sqrt(gap*gap+c2*4*pi*pi*rad/(L*L))));
      for(int y=0;y<5;y++)displacement[((w*n+i)*n+j)*5+y]+=phi*mode[y];
      T base=phi*rho;''')
s=s.replace(' OK(cudaMemset(workspace,0,sizeof(Z)*m*m*m));',''' for(int i=0;i<values.size();i++)values[i]=Z{displacement[i].real(),displacement[i].imag()};
 OK(cudaMemcpy(b,values.data(),sizeof(Z)*values.size(),cudaMemcpyHostToDevice));
 transform_y<<<(m*n*n+255)/256,256>>>(m,n,b,a,c);
 transform_x<<<(m*m*n+255)/256,256>>>(m,n,c,a,workspace);
 transform_w<<<(m*m*m+255)/256,256>>>(m,n,workspace,a,position);
 OK(cudaMemset(workspace,0,sizeof(Z)*m*m*m));''')
s=s.replace('mx0,S,p);','mx0,S,p,u);')
Path('clock.cu').write_text(s)
t=Path('../positive/submit.py').read_text().replace('/tmp/plus147.','/tmp/radial147.')
Path('submit.py').write_text(t)
