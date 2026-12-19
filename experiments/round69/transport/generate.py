from pathlib import Path
s=Path('../../round68/matched/slab.cu').read_text()
s=s.replace('25*L','3*L').replace('25*N','3*N').replace('N*25','N*3').replace('int a=k/5,b=k%5','int a=k,b=1').replace('a=i/N/5,b=i/N%5','a=i/N,b=1').replace('(5*a+b)*L','a*L')
s=s.replace('int main(int argc',Path('meter.inc').read_text()+'\nint main(int argc')
s=s.replace(' for(int mode:{0,1,5}){',''' double* next;Reading* M;vector<Reading> readings(3*N);
 OK(cudaMalloc(&next,K*8));OK(cudaMalloc(&M,3*N*sizeof(Reading)));
 for(int kind:{0,1})for(int mode:{0,1,5}){''')
s=s.replace('    inject<<<(K+255)/256,256>>>(N,d1,t,profile+offset);','''    if(!kind){
     vector<double> impulse(N);
     for(int j=0;j<N;j++){double dw=remainder(dt*j-center[0],N*dt);impulse[j]=abs(dw)>4?0:.25/F*exp(-.05*dw*dw);}
     OK(cudaMemcpy(next,impulse.data(),N*8,cudaMemcpyHostToDevice));
     inject<<<(K+255)/256,256>>>(N,d1,t,next);
    }else{
    inject<<<(K+255)/256,256>>>(N,d1,t,profile+offset);''').replace('profile+offset+N);','profile+offset+N);}')
s=s[:s.index('   if(t>=3*F')]+'''   if(t>2*F&&(t-2*F)%(5*F)==0){
    OK(cudaMemcpy(next,d2,K*8,cudaMemcpyDeviceToDevice));
    evolve<<<(K+255)/256,256>>>(N,next,d1,0);
    meter<<<3*N,128>>>(N,d1,d2,next,M);
    sample<<<(3*N+255)/256,256>>>(N,d1,result);
    OK(cudaMemcpy(out.data(),result,16*N*3,cudaMemcpyDeviceToHost));
    OK(cudaMemcpy(readings.data(),M,sizeof(Reading)*3*N,cudaMemcpyDeviceToHost));
    for(int k=0;k<3;k++){
     double re=0,im=0,energy=0,current=0,var=0,H=0,le=0,lv=0,lh=0;
     for(int j=0;j<N;j++){
       auto h=out[k*N+j];auto r=readings[k*N+j];double z=h.x*h.x+h.y*h.y;
       H+=z;energy+=r.e;var+=r.var;current+=r.j;
       re+=r.e*cos(2*pi*j/N);im+=r.e*sin(2*pi*j/N);
       if(abs(remainder(dt*j-center[t],N*dt))<=5){le+=r.e;lv+=r.var;lh+=z;}
     }
     printf("%.2f %d %d %d %d %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g\\n",v,kind,mode,k,t/F-2,center[t],N*dt*atan2(im,re)/(2*pi),hypot(re,im)/energy,energy,current,var,H,le,lv,lh);
    }
    fflush(stdout);
   }
'''+s[s.index('   if(t<602*F'):]
Path('slab.cu').write_text(s)
Path('launch.sh').write_text(Path('../../round68/matched/launch.sh').read_text().replace('0 .25 .35 .45','.23 .35 .45'))
