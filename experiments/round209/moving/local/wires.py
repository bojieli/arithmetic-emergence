from pathlib import Path
import hashlib,gzip,json,shutil,sys
def chunk(file,a,b):
    z=Path(file).read_text()
    return z[z.index(a):z.index(b)]
folder=Path('../'+sys.argv[1])
folder.mkdir(exist_ok=True)
label=sys.argv[2]
source='''from pathlib import Path
import sys,os,gzip,json,tempfile,hashlib
from fractions import Fraction as Q
here=Path(__file__).resolve().parent
root=here.parent/'''+repr(label)+'''
os.chdir(root)
for line in Path('archive.sha256').read_text().splitlines():
    h,p=line.split()
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
sys.path.insert(0,str(root))
from verify import row_data,estimate,linear,phase,pi,c2,sqrt,floor,bisect_left,tau,A,B,r,exp,speed,sin,cos,prepare,adversary
'''
source+=chunk('register.py','def raw_pair','def scan')
source+=chunk('certificate.py','def runs','def batch')
source+=chunk('causal.py','def plan','def batch')
source+=chunk('pathscore.py','def closest','def batch')
source+=Path('wires.inc').read_text()
(folder/'verify.py').write_text(source)
for n in ('causal.md','inventory.md','register.md','certificate.md'):shutil.copy(n,folder/n)
config=json.loads(Path('../'+label+'/cases.json').read_text())
raw={}
for n,c in config.items():
    if c['d']==8:
        raw[n+'.axial']=Path(n+'.axial').read_text()
        assert len(raw[n+'.axial'].splitlines())==100
(folder/'axial.gz').write_bytes(gzip.compress(json.dumps(raw).encode(),mtime=0))
files=sorted(p for p in folder.iterdir()if p.is_file()and p.name not in ('README.md','results.json','archive.sha256'))
(folder/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in files))
