from pathlib import Path
p=Path('parent.cu').read_text().replace('prep=200*d,readlen=240*d,nrec=3*2*27','prep=280*d,readlen=3,nrec=4*25*21*21')
p=p[:p.index('__global__ void readout')] + r'''
__global__ void capture(const double*S,double*out){
 int i=threadIdx.x+blockIdx.x*BS;
 if(i>=nrec)return;
 int x=i%25-12,y=i/25%21-10,w=i/25/21%21-10,r=i/25/21/21;
 out[i]=S[point(x,y,w+60*d*r)];
}
''' + p[p.index('int main()'):]
p=p.replace('size_t(48ULL*V)','size_t(0)')
p=p[:p.index(' double*host=')] + r'''
 OK(cudaMemset(u,0,V*16ULL));OK(cudaMemset(v,0,V*16ULL));
 for(int t=0;t<4;t++){
  step(prep+t);
  capture<<<(nrec+BS-1)/BS,BS>>>(S,out+t*nrec);
 }
 OK(cudaMemcpy(&bad,&fault,4,cudaMemcpyDeviceToHost));if(bad)return 7;
 OK(cudaMemcpy(records.data(),out,records.size()*8,cudaMemcpyDeviceToHost));
 if(fwrite(records.data(),8,records.size(),stdout)!=records.size())return 2;
 fprintf(stderr,"projected %d %d %d\n",n,d,prep);
}
'''
Path('model.cu').write_text(p)
