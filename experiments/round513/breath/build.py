from pathlib import Path
s=Path('sim.cpp').read_text().replace('N=round(400/h)','N=round(atof(argv[6])/h)').replace('(tangent?360:300)','atof(argv[7])').replace('round(.2/dt)','round(1./dt)')
a=s.index(' force(false);')
b=s.index(' for(int s=0;',a)
s=s[:a]+'''
 row D;
 for(int i=1;i<=N;i++){
   double r=i*h;
   D[i]=exp(-dt*.25*pow(max(0.,(r-(N*h-200))/200),3));
   int k=round(4*r);
   for(int c=0;c<C;c+=5){
     double av=0,bv=0;
     for(int j=0;j<5;j++){
      auto y=pre[1][c+j];
      double pr=(y[k-2]+8*(y[k+1]-y[k-1])-y[k+2])/3;
      v[c+j][i]=-1.5*u[c+j][i]-r*r*pre[2][c+j][k];
      q[c+j][i]=-1.5*p[c+j][i]-r*r*pr;
      av+=v[c+j][i]/5;
      bv+=q[c+j][i]/5;
     }
     for(int j=0;j<5;j++){
       v[c+j][i]-=av;q[c+j][i]-=bv;
       if(mode=="amp"){v[c+j][i]=u[c+j][i];q[c+j][i]=p[c+j][i];}
       u[c+j][i]+=H*v[c+j][i];p[c+j][i]+=H*q[c+j][i];
     }
   }
 }
''' +s[b:]
s=s.replace('p[c][i]+=.5*dt*a[c][i];if(tangent)q[c][i]+=.5*dt*b[c][i];','p[c][i]=D[i]*(p[c][i]+.5*dt*a[c][i]);if(tangent)q[c][i]=D[i]*(q[c][i]+.5*dt*b[c][i]);')
s=s.replace('p[c][i]+=.5*dt*a[c][i];u','p[c][i]=D[i]*p[c][i]+.5*dt*a[c][i];u').replace('q[c][i]+=.5*dt*b[c][i];v','q[c][i]=D[i]*q[c][i]+.5*dt*b[c][i];v')
s=s.replace('pre[4][C][1601]','pre[4][C][3205]').replace('in.read((char*)pre,sizeof(pre));assert(in);',"""
 for(int j=0;j<4;j++)for(int c=0;c<C;c++){
   in.read((char*)pre[j][c],1601*sizeof(double));assert(in);
   for(int k=1601;k<3205;k++){
     if(j==0)pre[j][c][k]=pre[0][c][1600]*1600/k;
     if(j==2)pre[j][c][k]=-4*pre[0][c][k]/k;
   }
 }
 """)
Path('breath.cpp').write_text(s)
