from pathlib import Path
s=Path('../../../round131/refined/model.cu').read_text().replace('NC=11','NC=12')
s=s.replace('double width,bool upper){','double width,bool upper,double momentum0){')
s=s.replace(' double a=0,b=0;\n for(unsigned z=0;z<5;z++){a+=sq', ''' double ca,sa;
 sincos(momentum0*.2*cent(wrap(w-d))/REF,&sa,&ca);
 double a=0,b=0;
 for(unsigned z=0;z<5;z++){a+=sq''')
s=s.replace('q[i]=f+env*co[z];\n  p[i]=g+env*(re*co[z]-im*si[z]);','''double cr=ca*co[z]-sa*si[z],sr=sa*co[z]+ca*si[z];
  q[i]=f+env*cr;
  p[i]=g+env*(re*cr-im*sr);''')
s=s[:s.index('__device__ void harmonic')]+Path('metrics.inc').read_text()+s[s.index('__global__ void reduce'):]
s=s.replace(' double *partial=',' double *cache=alloc(5ULL*V);\n double *partial=')
s=s.replace(' int center;',' int center,mode,sign,upper,r;double momentum0,speed;')
i=s.index('  if(t>=T){');j=s.index('  nonlinear<<<',i)
s=s[:i]+'''  if(t>=T){
   int z=t-T;
   if(!MIRROR){
    momentum<<<NB,BS>>>(q,p,prod,src,gamma,partial);
    reduce<<<NC,BS>>>(partial,output+z*NC);
   }else cudaMemset(output+z*NC,0,NC*8);
   if(z==0||z==40*REF){
    if(sign>0&&z>0)saveplus<<<NB,BS>>>(q,p,S,cache);
    if(sign<0){
     readout<<<NB,BS>>>(q,p,sq,sp,S,cache,partial,center,mode,gamma,momentum0,speed,upper,z>0);
     reduce<<<NC,BS>>>(partial,output+(40*REF+1+(z>0))*NC);
    }
   }
   if(z==40*REF)return;
  }
'''+s[j:]
s=s.replace('(40*REF+2)*NC','(40*REF+3)*NC')
i=s.index('  int mode,sign,upper;');j=s.index('  OK(cudaMemcpyFromSymbol',i)
s=s[:i]+'''  double width,real0,imag0;
  if(scanf("%d%d%d%d%lf%lf%lf%d%lf%lf",&center,&mode,&sign,&upper,&width,&real0,&imag0,&r,&momentum0,&speed)!=10)return 1;
  if(sign!=(i%2?-1:1))return 2;
  for(int z=0;z<5;z++){cc[z]=cos(2*M_PI*z*r/5);ss[z]=sin(2*M_PI*z*r/5);}
  OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
  OK(cudaMemcpyToSymbol(probe,r==1?ac:bc,sizeof(bc)));
  OK(cudaMemset(output,0,host.size()*8));
  inject<<<NB,BS>>>(sq,sp,q,p,center,mode,sign*b,real0,imag0,width*REF,upper,momentum0);
  for(int k=0;k<=40*REF;k++)advance(T+k);
'''+s[j:]
s=s.replace('trial %d %d %d %d %g\\n",center,mode,sign,upper,width','trial %d %d %d %d %g %d %.17g %.17g\\n",center,mode,sign,upper,width,r,momentum0,speed')
Path('model.cu').write_text(s)
