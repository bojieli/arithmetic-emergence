from pathlib import Path
import numpy as np,json
def freeze():
 sources=Path('../../round488/array')
 out=Path('frozen');out.mkdir(exist_ok=True)
 for nn in [3,4,5]:
    for suffix in (['first'] if nn==3 else ['*_initial']):
        for p in sorted((sources/f'cloudml{nn}'/'runs').glob(suffix+'.npy')):
            a=json.loads(p.with_suffix('.args.json').read_text())
            assert a['rule']=='orig' and a['NY']==5 and a['pin']==1
            x=np.load(p).reshape(-1,5,5,5)
            W=((x-1)@np.exp(4j*np.pi*np.arange(5)/5)).transpose(0,2,1)
            np.savez_compressed(out/(p.stem+'.npz'),W=W,args=json.dumps(a))
            print(p.stem,2*(len(x)-1),a['ymode'],a['dt'])
if __name__=='__main__':freeze()
