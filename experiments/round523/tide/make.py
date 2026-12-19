raw=open('odd.cpp').read().replace('2*(M==7 ? M-1 : M)+1','2*M-1')
i=raw.index('  if(n%lround')
j=raw.index('  for(int i=1;i<N;i++)',i)
raw=raw[:i]+"""
  if(n%lround(1/dt)==0){
   for(int i=0;i<=lround(160/h);i++)for(int mode=0;mode<M;mode++){
    double val[5]={},wr[5]={},wi[5]={}; double sum=0;
    for(int j=0;j<25;j++){
      int k=mode*25+j;
      double v= i ? now[25*M*i+k]/(i*h) : (mode ? 0 : (1.5*now[25*M+k]-.3*now[50*M+k]+now[75*M+k]/30)/h);
      wr[j/5]+=v*cos(4*M_PI*j/5);wi[j/5]+=v*sin(4*M_PI*j/5);
      sum+=v/25;
    }
    fwrite(wr,8,5,stdout);fwrite(wi,8,5,stdout);fwrite(&sum,8,1,stdout);
   }
  }
""" +raw[j:]
i=raw.index(' case 1:')
raw=raw[:i]+''.join(f' case {j}:return evolve<{j}>(h,dt,scale);\n' for j in [5,7,9,11,13])+' }\n return 1;\n}\n'
open('inertial.cpp','w').write(raw)
raw=raw.replace('wave((N+2)*M);','wave((N+2)*M),a((N+2)*M),b((N+2)*M);')
raw=raw.replace('  if(fread(wave.data(),8,(N+2)*M,stdin)!=(N+2)*M)return 3;', '''  if(n==0&&fread(b.data(),8,(N+2)*M,stdin)!=(N+2)*M)return 3;
  int ns=lround(1/dt);
  if(n%ns==0){
   a=b;
   if(n<nt&&fread(b.data(),8,(N+2)*M,stdin)!=(N+2)*M)return 3;
  }
  double f=(n%ns)*dt;
  for(int k=0;k<(N+2)*M;k++)wave[k]=(1-f)*a[k]+f*b[k];''')
open('inertial.cpp','w').write(raw)
