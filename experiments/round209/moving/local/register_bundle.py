from pathlib import Path
import shutil
dest=Path('../registration');dest.mkdir(exist_ok=True)
for name in ['certificate.md','register.md']:shutil.copy(name,dest/name)
a="""from pathlib import Path
import sys,os,gzip,json,tempfile,hashlib
from fractions import Fraction as Q
here=Path(__file__).resolve().parent
root=here.parent/'checks' if len(sys.argv)==1 else Path(sys.argv[1]).resolve()
os.chdir(root)
for line in Path('archive.sha256').read_text().splitlines():
    h,p=line.split()
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
sys.path.insert(0,str(root))
from verify import row_data,estimate,linear,phase,pi,c2,sqrt,floor,bisect_left
"""
for name,start,end in [('register.py','def raw_pair','def scan'),('certificate.py','def runs','def batch')]:
    s=Path(name).read_text()
    a+=s[s.index(start):s.index(end)]
a+='''
if __name__=='__main__':
    out={};refs={}
    cases=json.loads(Path('cases.json').read_text())
    raw=json.loads(gzip.decompress(Path('data.gz').read_bytes()))
    with tempfile.TemporaryDirectory()as tmp:
        os.chdir(tmp)
        for n,c in cases.items():
            free=c['d']==8
            p=n+('.probe'if free else '.txt')
            assert Path(p).name==p
            Path(p).write_text(raw[p])
            d=row_data(c,n,free)
            if not c['velocity']:
                refs[c['d']]=library([d[j]for j in range(270,421)],c['h']);continue
            a=out[n]=[exercise(refs[c['d']],[d[j]for j in range(start,394)],c['h'])for start in (294,304,314)]
            print(n)
            for q in a:
                print(' roots',len(q.get('candidates',[])),'initial age',q.get('start'),'timing',q.get('accepted'),'/',q.get('duration'),'radius',q['certificate'].get('at_least'),q.get('error',''))
        os.chdir(here)
    Path(root.name+'.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\\n')
'''
(dest/'verify.py').write_text(a)
