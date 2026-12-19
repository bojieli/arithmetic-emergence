from pathlib import Path
from jobs import job
import json
s=Path('original.cu').read_text().replace('int main(){',Path('additions.inc').read_text()+'\nint main(){')
s=s.replace('  for(int t=0;t<=c.steps;t++){','''  constexpr int cells=19*19*19;
  double *grid,*source;
  OK(cudaMalloc(&grid,cells*sizeof(double)));
  OK(cudaMalloc(&source,8*c.n*sizeof(double)));
  vector<double> hist(cells),reference(cells),cell0(cells),G(8*c.n);
  double last=0;
  for(int t=0;t<=c.steps;t++){
   if(t&&t%8==0&&id!=5)damp<<<(N/5+255)/256,256>>>(c,u,p,B,t,id);
   if(t<c.steps)torque<<<c.n,256>>>(c,u,source+(t%8)*c.n);''')
# At t=8j do not overwrite the preceding t−8 torque until all 8 previous values are copied.
s=s.replace('   if(t<c.steps)torque<<<c.n,256>>>(c,u,source+(t%8)*c.n);','''   if(t&&t%8==0)OK(cudaMemcpy(G.data(),source,G.size()*8,cudaMemcpyDeviceToHost));
   if(t<c.steps)torque<<<c.n,256>>>(c,u,source+(t%8)*c.n);''')
s=s.replace('    cout<<id<<" "<<t', '''    double integrated=0;
    if(t)for(int k=0;k<8;k++){
      double pos=last+remainder(center-last,double(c.n))*k/8;
      for(int w=0;w<c.n;w++)if(abs(.2*remainder(w-pos,double(c.n)))<=19.+1e-10)integrated+=G[k*c.n+w];
    }
    last=center;
    profile<<<cells,256>>>(c,u,(int)floor(center+1.),grid);
    OK(cudaMemcpy(hist.data(),grid,cells*8,cudaMemcpyDeviceToHost));
    if(!t){cell0=hist;reference=hist;}
    if(t==3616)reference=hist;
    double bh=0.,b0=0.,mass=0.,base=0.,first=0.;
    for(int j=0;j<cells;j++){
      mass+=hist[j];base+=reference[j];first+=cell0[j];
      bh+=sqrt(hist[j]*reference[j]);b0+=sqrt(hist[j]*cell0[j]);
    }
    bh/=sqrt(mass*base);b0/=sqrt(mass*first);
    if(t%1808==0){
      cout<<"profile "<<t;
      for(double v:hist)cout<<" "<<v;
      cout<<"\\n";
    }
    cout<<id<<" "<<t''')
s=s.replace('<<local_action*.008<<"\\n";','<<local_action*.008<<" "<<integrated<<" "<<mass<<" "<<bh<<" "<<b0<<"\\n";')
s=s.replace('  for(double*v:{u,p,B})','  OK(cudaFree(grid));OK(cudaFree(source));\n  for(double*v:{u,p,B})')
assert '<<bh' in s and 'last=center' in s
Path('matter.cu').write_text(s)
cases=[job(True,.16,9.5,a,500,1000,7232) for a in [.2,70,70,70,80,70]]
Path('cases.json').write_text(json.dumps(cases,indent=1)+'\n')
