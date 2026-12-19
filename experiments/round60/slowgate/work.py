"""Additional diagnostics for the switching protocol. Original outcome channels are untouched."""
from pathlib import Path
def inject(src):
    kernel=Path(__file__).with_name('work_kernel.cu').read_text()
    src=src.replace('__global__ void initvel',kernel+'\n__global__ void initvel')
    src=src.replace('    int frame=0;', '''    double *scratch_work; CK(cudaMalloc(&scratch_work,2048*8));
    auto functional=[&](bool energy){
      measure_work<<<2048,256>>>(u,v,m,dz,scratch_work,energy);
      double h[2048];CK(cudaMemcpy(h,scratch_work,sizeof(h),cudaMemcpyDeviceToHost));
      double sum=0;for(double x:h)sum+=x;return sum;
    };
    m.K=.25;
    double Hstart=functional(true),netWork=0,absWork=0;
    int frame=0;''')
    src=src.replace('printf("\\n");','printf(" %.17g %.17g %.17g\\n",Hstart,netWork,absWork);')
    src=src.replace('       m.K=active&&offset<10?(rate==31?0.:.0025):.25;', '''       double knew=active&&offset<10?(rate==31?0.:.0025):.25;
       if(knew!=m.K && !pilot){
          double W=(knew-m.K)*functional(false);netWork+=W;absWork+=abs(W);
       }
       m.K=knew;''')
    src=src.replace('    }\n }\n for(auto ptr:{u,v,w,q,Q})','    }\n    CK(cudaFree(scratch_work));\n }\n for(auto ptr:{u,v,w,q,Q})')
    assert src.count('CK(cudaFree(scratch_work))')==1 and 'Hstart,netWork' in src
    return src
def split(root):
    main=[];work=[]
    for line in (root/'combined.txt').read_text().splitlines():
        r=line.split()
        assert len(r)==37
        main.append(' '.join(r[:34]))
        if r[4]=='60':work.append(' '.join(r[:4]+r[34:]))
    (root/'switch.txt').write_text('\n'.join(main)+'\n')
    (root/'work.txt').write_text('\n'.join(work)+'\n')
