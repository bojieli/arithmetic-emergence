from pathlib import Path
s=Path('../../round306/energy/triad.cu').read_text()
s=s.replace('Wave wave[7];','Wave wave[2]; int idx[8];')
s=s.replace('void init(Run r,double *x,double *p)','void init(Run r,double *x,double *p,double *basis)')
s=s[:s.index('   double a=row<8?')]+'''   if(row==0){
       double w=twopi*(((long long)i*(int)r.keep)%r.N)/r.N;
       sincos(w,basis+r.N+i,basis+i);
   }
'''+s[s.index('   x+=row*r.N;'):]
s=s.replace('for(int k=0;k<7;k++)','for(int k=0;k<2;k++)').replace('sincos(t,&s,&c);','sincos(t+(k==0?twopi*row/12:0.),&s,&c);')
s=s.replace('v[w.i]*v[w.j]*','')
s=s.replace('void reduceMean(Run r,const double *input','void project(Run r,const double *basis,const double *input')
s=s.replace('row*length;', '(final?row:row/2)*length;').replace('j<length?v[j]:0.;','j<length?v[j]*(final?1.:basis[(row%2)*r.N+j]):0.;')
s=s.replace('final?(1.-r.keep)*sum/r.N:sum','final?2*r.T*sum/r.N:sum')
s=s.replace('f0,f1,keep;', 'f0,f1,keep,T;')
s=s.replace('void evolve(Run r,const double*mean','void evolve(Run r,const double*basis,const double*mean')
s=s.replace('-mean[blockIdx.y]', '-(r.keep!=0?mean[blockIdx.y*2]*basis[i]+mean[blockIdx.y*2+1]*basis[r.N+i]:0.)')
s=s[:s.index('__device__ double square')]+s[s.index('__global__ void traces'):]
s=s.replace('int i=j==3?0:(r.wave[j].k+r.N)%r.N;', 'int i=(r.idx[j]+r.N)%r.N;').replace('8*row+t','16*row+t')
s=s.replace('   r.f0=r.on','''   double phase=twopi*r.keep/r.N;
   r.T=1-6*(r.K*(1-cos(phase))+r.H*(1-cos(5*phase)))/filterden;
   r.f0=r.on''')
s=s.replace('partial,12*blocks','partial,24*blocks').replace('mean,12*sizeof(double)','mean,24*sizeof(double)')
s=s.replace('init<<<grid,64,0,stream>>>(r,x,p);','init<<<grid,64,0,stream>>>(r,x,p,E);')
s=s.replace('reduceMean<<<dim3(blocks,12),256,0,stream>>>(r,F','if(r.keep)project<<<dim3(blocks,24),256,0,stream>>>(r,E,F').replace('reduceMean<<<dim3(1,12),256,0,stream>>>(r,partial','if(r.keep)project<<<dim3(1,24),256,0,stream>>>(r,E,partial')
s=s.replace('stream>>>(r,mean,','stream>>>(r,E,mean,').replace('96*sizeof(cd)','192*sizeof(cd)').replace('series(96)','series(192)').replace('traces<<<12,8','traces<<<12,16').replace('j<8;j++','j<16;j++').replace('series[row*8+j]','series[row*16+j]')
s=s.replace('    run(r,horizon,limit);','''    for(auto &v:r.idx)if(scanf("%d",&v)!=1)exit(4);
    if(time(nullptr)>=limit)exit(9);
    run(r,horizon,limit);''')
Path('routes.cu').write_text(s)
