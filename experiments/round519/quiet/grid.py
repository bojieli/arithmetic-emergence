from predict import *
import predict as model
import subprocess
orig=subprocess.check_output
def override(args,**kw):
 args[0]='./grid';return orig(args,**kw)
subprocess.check_output=override
execsrc=Path('predict.py').read_text().split('def tests')[0].split('def run(arg):')[-1]
exec('def search(arg):'+execsrc.replace("f'p_", "f'g_").replace('reshape(-1,12)','reshape(-1,22)').replace('E=y[:,10]*4*np.pi*h/25','E=y[:,10]*4*np.pi*h/25,R=y[:,12:].reshape(-1,2,5)@np.exp(4j*np.pi*np.arange(5)/5)'))
def tests():
 for S in range(400,726,25):
    for D in range(100,301,20):
        T=2*S+D+120
        for w in [.394591845,.407]:
            yield (w,1,.05,T//2+230,S,.016,D,[0],f'{S}d{D}',T,0)
if __name__=='__main__':
 with ThreadPoolExecutor(16) as p:list(p.map(search,tests()))
