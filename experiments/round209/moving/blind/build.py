from pathlib import Path
s=Path('../local/clock.cu').read_text()
a=s.index('   int i=((w+mid+m)%m')
b=s.index('   auto z=',a)
s=s[:a]+'''   int u0=cp<0?centers.x:0,v0=cp<0?centers.y:0,c0=cp<0?centers.z:0;
   int i=((w+mid+c0+m)%m*m+(y+v0+m)%m)*m+(x+u0+m)%m;
'''+s[b:]
a=s.index('__global__ void screen')
b=s.index('__global__ void signal',a)
s=s[:a]+'''
// Relative sensor offsets for the scoring apparatus. No detector sees these labels.
const int offsets[][3]={{0,0,0},{1,0,0},{0,1,0},{0,2,0},{-1,-1,0},{0,0,15},
                        {10,0,-15},{7,-6,15},{-16,12,0}};
constexpr int NCH=8;
__device__ inline Z phase2(int k){return tw((2*k%5+5)%5);}
__global__ void screen(Config r,const Z*u,const Z*p,const Z*S,Z*out,double g,double gp,
                       int a,int b,int center,int edge){
 int j=blockIdx.x*128+threadIdx.x,m=r.m;
 if(j>=2*edge+1)return;
 int w=(j-edge+center+m)%m;
 Z U[NCH]={},P[NCH]={};
 for(int i=-2;i<=2;i++)for(int k=-2;k<=2;k++){
   int x=a+i,y=b+k;
   auto z=obs(r,(w*m+(y+m)%m)*m+(x+m)%m,u,p,S,g,gp);
   Z raw=phase2(-x*y),xy=phase2(x*k)*raw;
   for(int s=0;s<5;s++){
      Z weight=((k+s)%5==0?1.:chi)*(phase2(s*i)*xy);
      U[s]=U[s]+weight*z.u;P[s]=P[s]+weight*z.p;
   }
   Z weight=(k?chi:1.)*raw;
   U[5]=U[5]+weight*z.u;P[5]=P[5]+weight*z.p;
   weight=(k?chi:1.)*(phase2(a*k)*raw);
   U[6]=U[6]+weight*z.u;P[6]=P[6]+weight*z.p;
   if(!i&&!k){U[7]=raw*z.u;P[7]=raw*z.p;}
 }
 for(int s=0;s<NCH;s++){
   double scale=s==7?1.:1./(5*(1+4*chi*chi));
   out[s*(2*edge+1)+j]=scale*U[s];
   out[(s+NCH)*(2*edge+1)+j]=scale*P[s];
 }
}
'''+s[b:]
s=s.replace('cudaMalloc(x,32ULL*m)','cudaMalloc(x,32ULL*m*NCH)').replace('det(2*m)','det(2*m*NCH)')
s=s.replace(' vector<Row> rows(m);',' ofstream archive("aperture.bin",ios::binary);\n vector<Row> rows(m);')
a=s.index('    if(time>26.999')
b=s.index('   if(t==steps)',a)
s=s[:a]+'''    if(time>26.999&&time<42.001){
       int reach=lround(4.5/h),range=lround(4/h),D=2*range+1;
       if(D*nball>nb*m||D>m)exit(12);
       int index=lround(time*10);
       int np=(nom==0||index==294)?2:1;
       int has=(index>=294&&index<=393);
       int header[3]={index,np,has};
       archive.write((char*)header,sizeof(header));
       for(auto &pos:offsets){
         int ax=pos[0],ay=pos[1],az=pos[2];
         screen<<<(2*reach+128)/128,128>>>(r,u,p,S,sensor,g,gp,ax,ay,az,reach);
         size_t count=sizeof(Z)*(2*reach+1)*NCH*np;
         OK(cudaMemcpy(det.data(),sensor,count,cudaMemcpyDeviceToHost));
         archive.write((char*)det.data(),count);
         if(has){
           int4 origin4=make_int4(ax,ay,az,0);
           ball<<<dim3(nball,D),256>>>(r,u,p,S,part,g,gp,origin4,-range);
           sumrows<<<D,256>>>(part,out,nball);
           OK(cudaMemcpy(rows.data(),out,sizeof(Row)*D,cudaMemcpyDeviceToHost));
           for(int a=0;a<D;a++){
             double w[]={rows[a].y[0]/total.y[0],rows[a].y[1]/total.y[1]};
             archive.write((char*)w,sizeof(w));
           }
         }
       }
       if(!archive)exit(17);
    }
   }
'''+s[b:]
Path('clock.cu').write_text(s)
