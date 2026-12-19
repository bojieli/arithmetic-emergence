from pathlib import Path
s=Path('../../round90/jointcollision/stable.cu').read_text()
a=s.index('__global__ void write');b=s.index('__global__ void step')
s=s[:a]+'''__global__ void inputs(double*u,int N,int a,int b,double amp,double phi,double psi,double mod){
 int i=blockIdx.x*T+threadIdx.x;if(i>=N)return;
 int w=i/D,x=i/(5*M)%M,y=i/5%M,z=i%5,P=N/D,L=P/5;
 double perturb=mod*sin(tau*w/P);
 if(x%5==a&&y==12)u[i]+=amp*cos(tau*((4*w+L*z)%P)/P+phi+perturb);
 const int delta[5]={10,6,2,-2,-6};
 if(b>=0&&y==12+delta[b])u[i]+=amp*cos(tau*((3*w+2*L*z)%P)/P+psi-perturb);
}
'''+s[b:s.index('__global__ void readout')]
Path('origin.cu').write_text(s+Path('detector.inc').read_text())
