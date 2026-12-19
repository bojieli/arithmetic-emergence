from pathlib import Path
s=Path('canon.cu').read_text().replace('constexpr int NS=57;','constexpr int NS=64;')
s=s.replace('T seed){','T seed,double K,double ratio){')
s=s.replace(' T t=seed*s+a*cs[z];',''' double ang=dw*K;
 double qr=a*(cs[z]*cos(ang)-sn[z]*sin(ang)),qi=a*(sn[z]*cos(ang)+cs[z]*sin(ang));
 T t=seed*s+qr;''').replace('p[i]=m*a*sn[z]','p[i]=m*ratio*qi')
s=s.replace('lin,bc,seed);','lin,bc,seed,atof(argv[13]),atof(argv[14]));')
s=s.replace('int first,int free_mode){','int first,int free_mode,int side,double center,double K){')
s=s.replace(' if(j<N*N*N){\n  int x=j/(N*N),y=(j/N)%N,w=j%N;', ''' if(j<(side?side*side*side:N*N*N)){
  int x=j/(N*N),y=(j/N)%N,w=j%N;
  if(side){
   x=N/2+j/(side*side)-side/2;y=N/2+(j/side)%side-side/2;
   w=N/2+j%side-side/2+int(round(center));
  }
  if(x>=0 && y>=0 && w>=0 && x<N && y<N && w<N){''')
s=s.replace('double r2=dx*dx+dy*dy+dw*dw,r=sqrt(r2);','double delta=dw-center,r2=dx*dx+dy*dy+delta*delta,r=sqrt(r2);')
s=s.replace('a.u[26]=r>=3*R?A:0;', '''a.u[57]=ac*dx;a.u[58]=ac*dy;a.u[59]=ac*dw;a.u[60]=ac*dw*dw;
  a.u[61]=wt*dw;a.u[62]=energy*dw;a.u[63]=u1*dw;
  if(side){
   double rw=R/3.,H=exp(-.5*r2/(rw*rw))*dprof[3+x%5];
   double X=m*cr-pm,Y=m*ci+pe;double co=cos(K*delta),si=sin(K*delta);
   double mask=(dx==0&&dy==0)?fmax(0.,1-abs(delta)):0.;
   a.u[0]=r<=R?ac:0;a.u[1]=r<=2*R?ac:0;
   a.u[2]=r<=R?energy:0;a.u[3]=r<=2*R?energy:0;
   a.u[4]=H*X;a.u[5]=H*Y;
   a.u[6]=H*(X*co+Y*si);a.u[7]=H*(Y*co-X*si);
   a.u[8]=mask*X;a.u[9]=mask*Y;
   a.u[10]=mask*av;a.u[11]=mask*ac;
   a.u[12]=r<=2*R?(dw-center)*ac:0;
   a.u[13]=r<=2*R?r2*ac:0;
   a.u[14]=H*sqrt(X*X+Y*Y);
   a.u[15]=r<=2*R?ac*delta*delta:0;
   a.u[16]=r<=2*R?bc:0;
  }
  a.u[26]=r>=3*R?A:0;''')
s=s.replace(' }\n __shared__ double sh',' }}\n __shared__ double sh')
s=s.replace('k==0,lin);reduce','k==0,lin,0,0.,0.);reduce')
s=s.replace('   printf("%.10g",k*dt);','''   double center=h.u[59]/h.u[30];if(!isfinite(center))return 6;
   int side=4*R+3,n2=(side*side*side+127)/128;
   if(n2>nb)return 5;
   measure<<<n2,128>>>(q,p,pp,e,b,pr,buf,N,R,k==0,lin,side,center,atof(argv[13]));
   reduce<<<2048,64>>>(buf,n2,tmp);reduce<<<1,64>>>(tmp,2048,ans);
   Stat extra;CK(cudaMemcpy(&extra,ans,sizeof(Stat),cudaMemcpyDeviceToHost));CK(cudaDeviceSynchronize());
   printf("%.10g",k*dt);''')
s=s.replace('return 3;}printf','return 3;}for(int l=0;l<17;l++)printf(" %.14g",extra.u[l]);printf')
Path('motion.cu').write_text(s)
