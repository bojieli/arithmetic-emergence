from pathlib import Path
s=Path('meet.cu').read_text().replace('int M=100','int M=BOX').replace('int a,int b,double amp','int a,int b,double amp,int pilot')
s=s.replace('const int delta','if(a>=0&&(M-x)%5==a&&y==M-12)u[i]+=amp*cos(tau*((4*w+L*(z+pilot))%P)/P);\n const int delta')
s=s.replace('if(b>=0&&y==12+delta[b])','if(b>=0&&(y==12+delta[b]||y==M-12-delta[b]))').replace('a,b,N);','a,b,N);')
s=s.replace('x=i/500%M','x=i/(5*M)%M').replace('x=i/500;','x=i/(5*M);').replace('500*','(5*M)*').replace('i%500','i%(5*M)').replace('m+2500','m+25*M').replace('50)continue','M/2)continue').replace('100-y','M-y').replace('y<50','y<M/2')
s=s.replace('i/10000,x=i/100%M,y=i%M','i/(M*M),x=i/M%M,y=(i%M+M-atoi(argv[7]))%M')
s=s.replace('i,j,amp);','i,j,amp,atoi(argv[6]));')
s=s.replace('int main(','''__global__ void sample(const double*u,double*out){
 int w=blockIdx.x,x=threadIdx.x;
 if(x>=M)return;
 const int r[4]={-5,-1,1,5};
 for(int j=0;j<4;j++){
    int pos=D*w+5*(M*x+12+r[j]);
    out[4*(w*M+x)+j]=u[pos];
 }
}
int main(''')
s=s.replace('int cursor=0;', '''int cursor=0;
 OK(cudaMemcpy(u,a,N*8,cudaMemcpyDeviceToDevice));
 OK(cudaMemcpy(v,b,N*8,cudaMemcpyDeviceToDevice));
 advance(u,v,pre);
 double *points; OK(cudaMalloc(&points,4*P*M*8));
 sample<<<P,512>>>(u,points);
 vector<double> forecast(4*P*M);
 OK(cudaMemcpy(forecast.data(),points,forecast.size()*8,cudaMemcpyDeviceToHost));
 fwrite(forecast.data(),sizeof(double),forecast.size(),stdout);''')
Path('mirror.cu').write_text(s)
