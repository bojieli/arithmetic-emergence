from pathlib import Path
import json
src=Path('../../round96/core')
s=(src/'matter.cu').read_text().replace('int main(){',Path('detector.inc').read_text()+'\nint main(){')
s=s.replace('fmax(r,z)/c.width-1.5','2*fmax(r,z)/c.width-1.5')
s=s.replace('  double last=0;', '''  Cell *cellsGPU;
  Summary *sumsGPU;
  OK(cudaMalloc(&cellsGPU,cellCount*sizeof(Cell)));
  OK(cudaMalloc(&sumsGPU,nparts*sizeof(Summary)));
  vector<Summary> sums(nparts);
  double last=0;''')
s=s.replace('    double integrated=0;', '''    if(t>=3616){
     int mid=floor(center+.5);
     fidelity<<<nparts,256>>>(c,u,p,B,t,mid,cellsGPU,sumsGPU);
     OK(cudaMemcpy(sums.data(),sumsGPU,nparts*sizeof(Summary),cudaMemcpyDeviceToHost));
     Summary totalF={};
     for(auto &r:sums)for(int k=0;k<11;k++)totalF.v[k]+=r.v[k];
     cout<<"corr "<<t<<" "<<mid;
     for(auto q:totalF.v)cout<<" "<<q;
     cout<<"\\n";
    }
    double integrated=0;''')
s=s.replace('  OK(cudaFree(grid));','  OK(cudaFree(cellsGPU));OK(cudaFree(sumsGPU));\n  OK(cudaFree(grid));')
assert 'fidelity<<<' in s and '2*fmax(r,z)' in s
Path('matter.cu').write_text(s)
Path('cases.json').write_text(json.dumps(json.loads((src/'cases.json').read_text())[:3],indent=1)+'\n')
Path('launch.py').write_text((src/'launch.py').read_text().replace('[0,1,2,3]','[1,2,0]'))
