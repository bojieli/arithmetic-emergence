from pathlib import Path
s=Path('../motion/motion.cu').read_text()
s=s.replace('double K,double ratio){','double K,double ratio,double stretch){')
s=s.replace(' double U=psi(rr,pr),s=', ''' rr/=stretch;
 double U=psi(rr,pr)/pow(stretch,1.5),s=''').replace('double a=amp*U*sqrt','s/=stretch;double a=amp*U*sqrt')
s=s.replace('atof(argv[14]));','atof(argv[14]),atof(argv[15]));')
# 13 samples in W, each with offsets center, x±5, y±5. 5 real labels, q and centered P.
s=s.replace('template<class U>U*alloc', '''__global__ void readout(const T*q,const T*p,const T*pp,int N,int center,bool first,double* result){
 int i=threadIdx.x;
 if(i>=325)return;
 int axis=i/5%5,z=i%5,dw=i/25-6;
 int x=N/2+5*((axis==1)-(axis==2)),y=N/2+5*((axis==3)-(axis==4));
 int w=wrap(N/2+center+dw,N);
 int j=idx(x,y,z,w,N);
 result[2*i]=q[j];result[2*i+1]=first?p[j]:.5*((double)p[j]+pp[j]);
}
template<class U>U*alloc''')
s=s.replace(' auto start=chrono', ''' auto pts=alloc<double>(650);
 FILE* dump=fopen(argv[16],"wb");if(!dump)return 9;
 auto start=chrono''')
s=s.replace('   printf("%.10g",k*dt);','''   readout<<<1,384>>>(q,p,pp,N,int(round(center)),k==0,pts);
   double trace[650];CK(cudaMemcpy(trace,pts,sizeof(trace),cudaMemcpyDeviceToHost));
   if(fwrite(trace,8,650,dump)!=650)return 10;
   printf("%.10g",k*dt);''')
s=s.replace(' fprintf(stderr,"%d R%d',' fclose(dump);\n fprintf(stderr,"%d R%d')
Path('diag.cu').write_text(s)
