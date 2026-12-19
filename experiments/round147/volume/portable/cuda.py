"""Fresh local GPU replay. Expose one available GPU with sufficient memory."""
from design import *
from tempfile import TemporaryDirectory
import subprocess
if __name__=='__main__':
    with TemporaryDirectory()as tmp:
        exe=tmp+'/clock'
        subprocess.run(['nvcc','-std=c++17','-O3','-arch=native','clock.cu','-o',exe],check=True)
        for j in (0,1):
            for name,c in jobs(j).items():
                if Path(name+'.txt').exists():continue
                Path(name+'.json').write_text(json.dumps(c,indent=1)+'\n')
                record=' '.join(map(str,sequence(c)))+'\n'
                out=subprocess.check_output([exe],input=record,text=True)
                Path(name+'.txt').write_text(out)
                print(name,flush=True)
