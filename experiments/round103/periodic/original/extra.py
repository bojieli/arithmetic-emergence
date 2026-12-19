from pathlib import Path
import json
s=Path('base/matter.cu').read_text()
torque=s[s.index('__global__ void torque'):s.index('__global__ void profile')]
s=s.replace('int main(){',Path('modes.inc').read_text()+'\n'+torque.replace('void torque','void torque2').replace('2*pi*k/5','4*pi*k/5')+'\nint main(){')
s=s.replace('  double last=0;', '''  double *source2; Modes *bands;
  OK(cudaMalloc(&source2,8*c.n*sizeof(double)));
  OK(cudaMalloc(&bands,c.n*sizeof(Modes)));
  vector<Modes> H(c.n); vector<double>H2(8*c.n);
  double last=0;''')
s=s.replace('   if(t<c.steps)torque<<<', '''   if(t&&t%8==0)OK(cudaMemcpy(H2.data(),source2,H2.size()*8,cudaMemcpyDeviceToHost));
   if(t<c.steps)torque2<<<c.n,256>>>(c,u,source2+(t%8)*c.n);
   if(t%8==0){
    modes<<<c.n,256>>>(c,u,p,bands);
    OK(cudaMemcpy(H.data(),bands,H.size()*sizeof(Modes),cudaMemcpyDeviceToHost));
   }
   if(t<c.steps)torque<<<''')
s=s.replace('    last=center;', '''    double integrated2=0;
    if(t)for(int k=0;k<8;k++){
      double pos=last+remainder(center-last,double(c.n))*k/8;
      for(int w=0;w<c.n;w++)if(abs(.2*remainder(w-pos,double(c.n)))<=19.+1e-10)integrated2+=H2[k*c.n+w];
    }
    double c1=0,s1=0,c2=0,s2=0;Modes sum={};
    for(int w=0;w<c.n;w++){
     bool inside=abs(.2*remainder(w-center,double(c.n)))<=19.+1e-10;
     for(int j=0;j<6;j++)if(j<2||inside)sum.v[j]+=H[w].v[j];
     double r=cos(2*pi*w/c.n),g=sin(2*pi*w/c.n);
     c1+=r*M[w].f[4];s1+=g*M[w].f[4];
     c2+=r*H[w].v[0];s2+=g*H[w].v[0];
    }
    cout<<"bands "<<t<<" "<<integrated2;
    for(double a:sum.v)cout<<" "<<.008*a;
    cout<<" "<<c.n*.2*atan2(s1,c1)/(2*pi)<<" "<<c.n*.2*atan2(s2,c2)/(2*pi);
    cout<<" "<<hypot(c1,s1)/moments.f[4]<<" "<<hypot(c2,s2)/sum.v[0]<<"\\n";
    last=center;''')
s=s.replace('  OK(cudaFree(grid));','  OK(cudaFree(source2));OK(cudaFree(bands));\n  OK(cudaFree(grid));')
s=s.replace('if(t&&t%8==0&&id!=5)damp<<<(N/5+255)/256,256>>>(c,u,p,B,t,id,last);','// All launches are periodic without interventions.')
assert 'torque2<<<' in s and 'damp<<<' not in s and 'bands ' in s
Path('matter.cu').write_text(s)
s=Path('base/launch.py').read_text().replace('test.sha256','extended.sha256').replace('[5]):','[5,0]):')
Path('launch.py').write_text(s)
v=json.loads(Path('base/cases.json').read_text())
v[0]['amp']=.2
Path('cases.json').write_text(json.dumps(v,indent=1)+'\n')
