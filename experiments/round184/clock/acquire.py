import os,subprocess as sp,tempfile,sys
from pathlib import Path
for k in ['OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
with tempfile.TemporaryDirectory()as temp:
    basis=sp.check_output([sys.executable,'basis.py','120','24','--strict'])
    for name in ['rest','launch']:
        exe=Path(temp)/name
        sp.run(['c++','-O3','-std=c++17',name+'.cpp','-o',exe],check=True)
        for label,(s,mu,sx,mx) in [('focal',(.2,.9,.3,.65)),('broad',(.4,.75,.4,.75))]:
            for k in ([0] if name=='rest' else [.075,.125,.175,.225,.275,-.175]):
                path=Path(label+str(k)+'.dat')
                with path.open('wb') as f:sp.run([exe,*map(str,[24,120,s,mu,k,sx,mx])],input=basis,stdout=f,check=True)
                print(path,flush=True)
