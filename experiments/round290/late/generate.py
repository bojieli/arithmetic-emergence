from pathlib import Path
s=Path('original.cu').read_text()
s='#include <ctime>\n'+s
s=s.replace('double *p,int A,int B,int C)','double *p)').replace('int v[4]={A,B,C,1};','''int row=blockIdx.y;
   int v[4]={row<4?1:row<8?-1:0,(row&2)?-1:1,(row&1)?-1:1,1};
   x+=row*r.N;p+=row*r.N;''')
for label,fields in [('smooth','xsb'),('grad','sbF'),('evolve','xpF'),('pack','xpy')]:
    a=s.index('__global__ void '+label);b=s.index('if(i>=r.N)return;',a)
    s=s[:b]+''.join(x+'+=blockIdx.y*r.N*'+('2' if x=='y' else '1')+';' for x in fields)+s[b:]
s=s.replace('if(i>=r.N)return;\n    cd X','''bool valid=i<r.N;if(!valid)i=r.N-1;
    y+=2*blockIdx.y*r.N;E+=blockIdx.y*(gridDim.x+1);
    cd X''').replace('v[t]=value','v[t]=valid?value:0.')
s=s.replace('void run(Run r){','void run(Run r,int horizon,long limit){')
s=s.replace('int N=r.N,G=N/64;\n   if(N%64)exit(3);','int N=r.N,G=(N+63)/64;dim3 grid(G,12);')
s=s.replace('N*sizeof(double)','12*N*sizeof(double)').replace('2*N*sizeof(cd)','24*N*sizeof(cd)').replace('N,CUFFT_Z2Z,2','N,CUFFT_Z2Z,24')
s=s[:s.index('   std::vector<double> values')]+'''   std::vector<double> values(12*(G+1));
   cudaStream_t stream;CK(cudaStreamCreate(&stream));
   CK(cufftSetStream(plan,stream));
   init<<<grid,64,0,stream>>>(r,x,p);
   CK(cudaStreamSynchronize(stream));
   auto cycle=[&](){
      for(int j=0;j<4;j++){
         smooth<<<grid,64,0,stream>>>(r,x,s,b);
         grad<<<grid,64,0,stream>>>(r,s,b,F);
         evolve<<<grid,64,0,stream>>>(r,(j==0||j==3)?r.f0:r.f1,x,p,F);
         std::swap(p,x);
      }
   };
   cudaGraph_t graph;
   cudaGraphExec_t exec;
   CK(cudaStreamBeginCapture(stream,cudaStreamCaptureModeThreadLocal));
   for(int j=0;j<32;j++)cycle();
   CK(cudaStreamEndCapture(stream,&graph));CK(cudaGraphInstantiate(&exec,graph,nullptr,nullptr,0));
   int periods=0;
   auto record=[&](){
      pack<<<grid,64,0,stream>>>(r,y,x,p);
      CK(cufftExecZ2Z(plan,y,y,CUFFT_FORWARD));
      score<<<grid,64,0,stream>>>(r,y,E);
      CK(cudaStreamSynchronize(stream));
      CK(cudaMemcpy(values.data(),E,12*(G+1)*sizeof(double),cudaMemcpyDeviceToHost));
      int row=0;
      for(int A:{1,-1,0})for(int B:{1,-1})for(int C:{1,-1}){
        long double total=0;
        int j=row++*(G+1);
        for(int t=0;t<G;t++)total+=values[j+t];
        if(!std::isfinite(total))exit(4);
        printf("%d %d %d %d %d %.20Lg %.17g\\n",r.id,A,B,C,periods,total,values[j+G]);
      }
      fflush(stdout);
   };
   record();
   std::vector<int> observe;
   for(int v=1;v<horizon;v*=2)observe.push_back(v);
   for(int j=1;j<=32;j++)observe.push_back((int)((long long)j*horizon/32));
   std::sort(observe.begin(),observe.end());
   for(int target:observe){
      if(periods==target)continue;
      while(periods+32<=target){
         CK(cudaGraphLaunch(exec,stream));periods+=32;
         if(periods%4096==0){CK(cudaStreamSynchronize(stream));if(time(nullptr)>=limit)exit(9);}
      }
      while(periods<target){cycle();periods++;}
      record();
   }
   CK(cudaGraphExecDestroy(exec));CK(cudaGraphDestroy(graph));CK(cudaStreamDestroy(stream));
'''+s[s.index('   fflush(stdout);CK(cufftDestroy(plan))'):]
s=s.replace('int main(){','int main(int argc,char **argv){\n  long limit=std::atol(argv[1]);int horizon;').replace('while(scanf("%d%d%d%lf"','while(scanf("%d",&horizon)==1&&scanf("%d%d%d%lf"').replace('run(r);','run(r,horizon,limit);')
Path('triad.cu').write_text('#include <algorithm>\n'+s)
p=Path('acquire.py')
z=Path('../../round272/bare/acquire.py').read_text().split("if __name__")[0]
z=z.replace('r272','r290').replace("'-T','-o','BatchMode=yes'","'-T','-o','ServerAliveInterval=20','-o','ServerAliveCountMax=6','-o','BatchMode=yes'")
z=z.replace('"$d/run"\n\'\'\']','"$d/run" 1797218400\n\'\'\']')
p.write_text(z)
