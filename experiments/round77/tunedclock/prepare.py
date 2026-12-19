from pathlib import Path
s=Path('clock.cu').read_text()
s=s.replace('int main(){',Path('mode.inc').read_text()+'\nint main(){')
s=s.replace('vector<Row> y(c.n);','vector<Row> y(c.n),extra(c.n);')
s=s.replace('    observe<<<','''    int block=(c.m*c.m+255)/256;
    harmonic<<<dim3(block,c.n),256>>>(c,u,p,part);
    collapse<<<c.n,256>>>(part,out,block);
    OK(cudaMemcpy(extra.data(),out,sizeof(Row)*c.n,cudaMemcpyDeviceToHost));
    observe<<<''')
s=s.replace('cout<<" "<<var*.008<<" "<<hypot(cs,sn)*.008<<"\\n";','''cout<<" "<<var*.008<<" "<<hypot(cs,sn)*.008;
    for(int l=0;l<4;l++){
      double r=0;
      for(int w=0;w<c.n;w++)if(l<2||abs(.2*remainder(w-center,double(c.n)))<=16+1.e-10)r+=extra[w].f[l];
      cout<<" "<<r*.008;
    }
    cout<<"\\n";''')
assert 'extra[w]' in s
Path('mode.cu').write_text(s)
