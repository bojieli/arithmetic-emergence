from pathlib import Path
s=Path('sheet.cu').read_text().replace('M=n/2+1','M=n').replace('nrec=3*2*27','nrec=20').replace('gamma0=.032','gamma0=GAMMA0').replace(' if(x>n/2){x=n-x;y=-y;}','')
s=s[:s.index('__global__ void inject')]+Path('inject.cu').read_text()+s[s.index('__device__ double lap'):]
s=s[:s.index('__global__ void readout')]+Path('read.cu').read_text()+s[s.index('int main()'):]
s=s.replace('+(readlen+1)*nrec*8ULL;','+chunks*(readlen+1)*nrec*8ULL+8ULL*dataLen;')
s=s.replace(' vector<double> records((readlen+1)*nrec);',' double*history;OK(cudaMalloc(&history,8ULL*dataLen));\n vector<double> records(size_t(readlen+1)*nrec*chunks);')
s=s.replace('   readout<<<nrec,BS>>>(a,out+t*nrec);','''   double e=t%4==1||t%4==2?1+.04*(-.8+.2*log(84.79318771573914)):1.;
   double*now=history+3ull*t*plane;
   slice<<<(3*plane+BS-1)/BS,BS>>>(a,now,sign,e);
   double ep=t%4==2||t%4==3?1+.04*(-.8+.2*log(84.79318771573914)):1.;
   if(sign<0&&t>=2)observe<<<chunks,BS>>>(now-2*plane,out+size_t(t-2)*nrec*chunks,id,p,ep);''')
start=s.index('  OK(cudaMemcpy(records.data()');end=s.index('  fprintf(stderr,"trial',start)
s=s[:start]+'''  if(sign<0){
   OK(cudaMemcpy(records.data(),out,records.size()*8,cudaMemcpyDeviceToHost));
   for(int j=0;j<(readlen-1)*nrec;j++){
    double x=0.;for(int i=0;i<chunks;i++)x+=records[j*chunks+i];
    if(fwrite(&x,8,1,stdout)!=1)return 2;
   }
   fflush(stdout);
  }
'''+s[end:]
Path('model.cu').write_text(s)
s=s.replace('double(x*x+y*y+w*w)','double(center(x)*center(x)+y*y+w*w)')
Path('model.cu').write_text(s)
