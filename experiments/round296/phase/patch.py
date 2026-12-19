from pathlib import Path
s=Path('../../round292/intervene/triad.cu').read_text()
s=s.replace('int v[4]={row<4?1:row<8?-1:0,(row&2)?-1:1,(row&1)?-1:1,1};','''double a=row<8?(row+1)*.25:row==8?2.5:row==9?3.:row==10?1.:2.;
    double v[4]={a,a,row<10?a:-a,1};''')
s=s.replace('void run(Run r,int horizon,long limit){','''__global__ void traces(Run r,const cd *y,cd *out){
   int row=blockIdx.x;
   int t=threadIdx.x;
   int j=t/2;
   int i=j==3?0:(r.wave[j].k+r.N)%r.N;
   out[8*row+t]=y[(2*row+t%2)*r.N+i];
}
void run(Run r,int horizon,long limit){''')
s=s.replace('int periods=0;', '''cd *spec;
   CK(cudaMalloc(&spec,96*sizeof(cd)));
   std::vector<cd> series(96);
   int periods=0;''')
start=s.index('      score<<<')
end=s.index('      fflush(stdout);',start)
s=s[:start]+'''      traces<<<12,8,0,stream>>>(r,y,spec);
      CK(cudaStreamSynchronize(stream));
      CK(cudaMemcpy(series.data(),spec,96*sizeof(cd),cudaMemcpyDeviceToHost));
      for(int row=0;row<12;row++){
          printf("%d %d %d",r.id,row,periods);
          for(int j=0;j<8;j++){
             cd u=series[row*8+j];
             if(!std::isfinite(u.x+u.y))exit(4);
             printf(" %.17g %.17g",u.x/N,u.y/N);
          }
          printf("\\n");
      }
'''+s[end:]
s=s.replace('CK(cudaFree(y));','CK(cudaFree(y));CK(cudaFree(spec));')
Path('triad.cu').write_text(s)
s=Path('../../round292/intervene/correction.py').read_text()
s=s.replace('return dict(uniform=', 'return dict(modal=[slope(x)*F for x in (p[0],p[2],p[3])], displacement=keep*.32*d*G*P**2,uniform=')
Path('correction.py').write_text(s)
