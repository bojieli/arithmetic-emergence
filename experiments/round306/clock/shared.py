from pathlib import Path
import sys,os,time,json,hashlib,subprocess
base=Path(__file__).resolve().parent
prior=(base/'../../round307/clock').resolve()
blind=(base/'../../round209/moving/blind').resolve()
os.chdir(blind)
sys.path.insert(0,str(blind))
import data
import analyze
from settings import setup
def panel(d,L,modes):
    return {f'd{d}L{L}{m}{"n" if v<0 else "p"}{round(1000*abs(v))}g{round(1000*g)}':setup(d,L,m,v,g)for m,v,g in modes}
z307=panel(4,50,[('rest',0,.032),('boost',.2,.032),('boost',.35,.032),('shift',.35,.032)])
def origin(c,n,t):
    cwd=Path.cwd()
    try:
        os.chdir(Path(n).parent)
        return data.origin_weights(c,Path(n).name,t)
    finally:os.chdir(cwd)
def runner(gpu,kernel=None):
    assert gpu in (2,3)
    s=(blind/'acquire.py').read_text().split('def wait_for_local')[0]
    s=s.replace(",'cloudml',",",'cloudml2',").replace('DEVICES=3',f'DEVICES={gpu}').replace('smi -i 3',f'smi -i {gpu}').replace('tmp/blind209','tmp/arith306/clock/blind209')
    s=s.replace('14,5,25','14,6,25')
    s=s.replace('origin_weights(c,name,rows)','origin(c,name,rows)')
    if kernel:s=s.replace('-arch=native','-arch=sm_90').replace("Path('clock.cu').read_text()",repr(str(kernel.read_text())))
    a={'origin':origin}
    exec(s,a)
    return a['run']
def score(folder,records):
    # Keep the external calibration library in the unmodified R209 directory.
    cwd=Path.cwd()
    try:
        library=analyze.external()
        analyze.external=lambda:library
        analyze.cases=lambda smoke:records
        os.chdir(folder)
        q=analyze.analyze(False)
        (folder/'results.json').write_text(json.dumps(q,indent=1,allow_nan=False)+'\n')
        return q
    finally:os.chdir(cwd)
