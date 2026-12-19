from pathlib import Path
s=Path('../../round721/tour/wave.cu').read_text()
s=s.replace('int k=p*125;', 'int j=blockIdx.y;int k=p*125;a+=j*125*n;b+=j*125*n;')
s=s.replace('if(it%stride==0&&p%(n/20)==0)o[2500*(it/stride)+125*(p/(n/20))+i]=x;', 'if(it%stride==0&&p==0)o[1500*(it/stride)+125*j+i]=x;')
s=s.replace('nt=lround(80/h),stride=lround(.4/h)','nt=lround(320/h),stride=lround(.4/h)').replace('v[125]','v[375]').replace('fread(v,8,125,stdin)!=125','fread(v,8,375,stdin)!=375')
s=s.replace('x(n*125)','x(n*1500)').replace('1)*2500','1)*1500')
s=s.replace('for(int p=0;p<n;p++)for(int i=0;i<125;i++)x[p*125+i]=v[i]*sin(4*M_PI*p/n)*pow(cos(M_PI*p/n),8);','for(int j=0;j<12;j++)for(int p=0;p<n;p++)for(int i=0;i<125;i++)x[(j*n+p)*125+i]=v[(j/4)*125+i]*cos(2*M_PI*(j%4)*p/n);').replace('step<<<n,128>>>','step<<<dim3(n,12),128>>>')
s=s.replace('fwrite(s.data(),8,s.size(),stdout);','''for(int t=0;t<=nt/stride;t++){printf("%g",t*.2);for(int j=0;j<12;j++){double z=0;for(int i=0;i<125;i++)z+=s[t*1500+j*125+i]*v[(j/4)*125+i];printf(" %.15g",z/1.25e-8);}puts("");}''')
Path('wave.cu').write_text(s)
