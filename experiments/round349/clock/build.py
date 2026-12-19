from pathlib import Path
s=Path('../../round209/moving/clock.cu').read_text()
s=s.replace('34.35','14.35')
s=s.replace('__global__ void previous(Config r,const Z*u,Z*p,int*bad){','''__global__ void incident(Config r,double*q,double*prev,double amp,int dir){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 Vertex l(i,r);double x=(l.a<=r.m/2?l.a:l.a-r.m)*r.h+dir*8.4;
 double z=amp*exp(-.5*x*x/(1.4*1.4));
 q[i]=z;prev[i]=z-r.h*dir*x*z/(1.4*1.4);
}
__global__ void seedprevious(Config r,const Z*S,const double*q,double*prev,const double*R){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 prev[i]+=.02*(C*(S[i].x-q[i])+smooth(r,i,R));
}
__global__ void previous(Config r,const Z*u,Z*p,int*bad,Z*S,double*R){''')
s=s.replace('force<false,false>(r,i,u,nullptr,nullptr)','force<true,true>(r,i,u,S,R)')
s=s.replace('previous<<<blocks,256>>>(r,u,p,bad);','''
 double pulse;int dir;cin>>pulse>>dir;if(!cin)return 17;
 incident<<<blocks,256>>>(r,q,prev,pulse,dir);
 prepare<<<blocks,256>>>(r,q,S);
 previous<<<blocks,256>>>(r,u,p,bad,S,R);
 seedprevious<<<blocks,256>>>(r,S,q,prev,R);
 ofstream series("aperture.bin",ios::binary);
 ''')
s=s.replace('if(gamma)','if(true)').replace('Row total={};','series.write((char*)sig.data(),sizeof(Z)*m);\n    Row total={};')
Path('collision.cu').write_text(s)
