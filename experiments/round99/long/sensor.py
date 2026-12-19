from pathlib import Path
def alter(src):
 s=(src/'matter.cu').read_text().replace('int main(){',Path('phase.inc').read_text()+'\nint main(){')
 s=s.replace('    double integrated=0;','''    if(t>=MIDPOINT){
     int mid=floor(center+.5);
     slices<<<side,256>>>(c,u,p,mid,cellsGPU,sumsGPU);
     OK(cudaMemcpy(sums.data(),sumsGPU,side*sizeof(Summary),cudaMemcpyDeviceToHost));
     cout<<"slices "<<t;
     for(int j=0;j<side;j++)cout<<" "<<sums[j].v[0]<<" "<<sums[j].v[1];
     cout<<"\\n";
    }
    double integrated=0;'''.replace('MIDPOINT','7232' if 'if(t>=7232)' in s else '3616'))
 assert 'slices<<<' in s
 Path('matter.cu').write_text(s)
 s=(src/'launch.py').read_text().replace('test.sha256','phase.sha256').replace('supplement.sha256','phase.sha256')
 Path('launch.py').write_text(s)
if __name__=='__main__':alter(Path('frozen'))
