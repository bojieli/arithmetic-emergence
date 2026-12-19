from send import *
from free import bands
from functools import lru_cache
from tempfile import TemporaryDirectory
@lru_cache(maxsize=3)
def tab(d,L,M):return bands(config(d,L,0.,0.,M))
if __name__=='__main__':
    with TemporaryDirectory()as td:
        exe=td+'/test'
        subprocess.run(['c++','-O3','-std=c++17','local.cpp','-o',exe],check=True)
        for j in map(int,sys.argv[1:]):
            for name,c in jobs(j).items():
                path=Path(name+'.probe')
                if c['gamma']or path.exists():continue
                text=' '.join(map(str,sequence(c)))+'\n'+tab(c['d'],c['period'],c['M'])
                path.write_text(subprocess.check_output([exe],input=text,text=True))
                print(name,flush=True)
