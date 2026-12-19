from pathlib import Path
f=Path('matter.cu')
s=f.read_text()
s=s.replace('int main(){',Path('gradient.inc').read_text()+'\nint main(){')
s=s.replace('    double integrated=0;', '''    {
     int mid=floor(center+.5);
     gradient<<<nparts,256>>>(c,u,mid,sumsGPU);
     OK(cudaMemcpy(sums.data(),sumsGPU,nparts*sizeof(Summary),cudaMemcpyDeviceToHost));
     Summary totalF={};
     for(auto &r:sums)for(int k=0;k<5;k++)totalF.v[k]+=r.v[k];
     cout<<"gradient "<<t;
     for(int j=0;j<5;j++)cout<<" "<<totalF.v[j];
     cout<<"\\n";
    }
    double integrated=0;''')
assert 'gradient<<<' in s
f.write_text(s)
p=Path('launch.py'); p.write_text(p.read_text().replace('test.sha256','supplement.sha256'))
