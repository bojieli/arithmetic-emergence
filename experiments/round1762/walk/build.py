from pathlib import Path
s=Path('../../round1760/medium/coupling.cu').read_text()
s=s[:s.index('__host__ __device__ double bond')]+'''int product(int p,int g){
 int x=p/5%5,y=p/25,z=p%5,a=g/5%5,b=g/25,c=g%5;
 return 25*((y+b)%5)+5*((x+a)%5)+(z+c+x*b)%5;
}
'''+s[s.index('__global__ void drift'):]
s=s.replace('int ell,int full){','int ell,int full,const double* coeff){').replace('bond(blockIdx.y,i-1,j),right=bond(blockIdx.y,i,j)','coeff[k+j-125],right=coeff[k+j]').replace('dt,ell,full);','dt,ell,full,deviceB);')
s=s.replace('T=9600,n=ceil((sqrt(B/.8)*T','T=4800,n=ceil((1.01*T')
s=s.replace(' double *a,*v;', ''' vector<double> coeff(5*L);
 double speeds[]={.45,.65,.90,1.10,1.45},renorm=0.;
 for(double c:speeds)renorm+=B/(5*c*c);
 int table[125],visits[125]={},other[125]={},pos=0,ring=0;
 for(int j=0;j<125;j++)table[j]=j%5;
 mt19937_64 mixer(1762000+atoi(argv[6]));
 shuffle(table,table+125,mixer);
 for(int i=0;i<=n;i++){
  for(int j=0;j<125;j++){
   int indices[]={0,product(pos,j),(ring+j)%125,(i+j)%125,j};
   for(int b=0;b<5;b++){
    double c=speeds[table[indices[b]]];
    coeff[b*L+i*125+j]=b?renorm*c*c:B;
   }
  }
  pos=product((__builtin_popcount(visits[pos]++)%2)?5:25,pos);
  ring=(ring+((__builtin_popcount(other[ring]++)%2)?1:2))%125;
 }
 if(1.45*sqrt(renorm)>1.01)return 5;
 double *deviceB;
 CK(cudaMalloc(&deviceB,coeff.size()*sizeof(double)));
 CK(cudaMemcpy(deviceB,coeff.data(),coeff.size()*sizeof(double),cudaMemcpyHostToDevice));
 double *a,*v;''').replace('bond(b,i,j)','coeff[k]')
Path('coupling.cu').write_text(s)
