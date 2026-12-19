from pathlib import Path
s=Path('../../round75/transfer/test.cu').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('n=500,m=251','n=300,m=151')
sub('__global__ void seed(double*u,double*p,int b){',r'''
__device__ double mask(int x,int y,int w,int profile){
 if(!profile)return 1.;
 x=min(x,n-x);y=min(y,n-y);
 int s=x*x+y*y+w*w;
 if(s>3600)return 0.;
 if(profile==1||s<=2500)return 1.;
 return .5+.5*cos(pi*(sqrt(double(s))-50.)/10.);
}
__global__ void seed(double*u,double*p,int b,int profile){''')
sub('.01*C[10*((z+2000-b*y)%5)]','.01*C[10*((z+2000-b*y)%5)]*mask(x,y,w,profile)')
sub('void addA(double*u,int a){','void addA(double*u,int a,int profile){')
sub('u[i]+=.01*C[2*((5*a*x+y)%25)]*((x+y+w)%2?-1:1);','u[i]+=.01*C[2*((5*a*x+y)%25)]*((x+y+w)%2?-1:1)*mask(x,y,w,profile);')
sub('if(w>90||w<30)','if(w>75)')
sub('out[w-30]','out[w]')
sub('double sign=2*atof(argv[1]);','double sign=2*atof(argv[1]);int profile=atoi(argv[2]);')
s=s.replace('256*61*sizeof(Read)','32*76*sizeof(Read)')
sub('obs(256*61)','obs(32*76)')
sub('>(u,p,b);','>(u,p,b,profile);')
sub('t<256','t<32')
sub('>(u,a);','>(u,a,profile);')
sub('out+t*61','out+t*76')
Path('test.cu').write_text(s)
