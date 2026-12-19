"""Score the L=90/120 subset. Reading archived data requires only Python 3."""
import os,gzip,json,hashlib,sys,tempfile
from pathlib import Path
from analysis import read,compare,metrics,timing,paths
from design import jobs
from geometry import geometry
root=Path(__file__).resolve().parent
def check():
    for line in (root/'archive.sha256').read_text().splitlines():
        checksum,f=line.split()
        assert hashlib.sha256((root/f).read_bytes()).hexdigest()==checksum,f
def evaluate(rows):
    states={};summary={};pairs={};checks={}
    for j in (0,1):
        for label,c in jobs(j).items():
            if rows:
                for ext in (['.txt','.json'] if c['gamma'] else ['.txt','.json','.spec','.ball']):
                    Path(label+ext).write_text(rows[label+ext])
            assert json.loads(Path(label+'.json').read_text())==c
            data,stop=read(c,label)
            assert stop==None and len(data)==151
            states[label]=data
            trial=metrics(c,data,stop)
            summary[label]=trial
            if not c['gamma']:
                ref,_=read(c,label,True)
                score=compare(data,ref)
                counted=json.loads(Path(label+'.ball').read_text())
                maximum=max(abs(data[75]['paths'][key][metric]-row[metric]) for key,row in counted.items() for metric in ('intensity','charge','momentum','negative'))
                assert maximum<1e-7 and max(score['signal'].values())<1e-7 and score['action']<1e-8
                checks[label]=dict(sphere_error=maximum,**score)
            else:
                trial['versus_free']=compare(data,states[label.split('g')[0]+'g0'])
            if not c['carrier']:continue
            rest=states[label.replace('k1g','k0g')]
            test={}
            for key in paths:
                row=timing(c,rest,data,key)
                if key!='axis':
                    sample=[]
                    for a,b in zip(rest,data):
                        floor=min(r['paths'][key][metric]for metric in ('intensity','charge')for r in (a,b))
                        sample.append([a['t'],floor])
                    row['shared']=[t for t,f in sample if f>.5]
                    row['late_bracket']=[sample[j]for j in (98,99)]
                test[key]=row
            pairs[label]=test
    return dict(validation=checks,trials=summary,pairs=pairs)
def main(raw=False):
    if raw:return evaluate(None)
    check()
    rows=json.loads(gzip.decompress((root/'primary.gz').read_bytes()))
    here=Path.cwd()
    try:
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            try:return evaluate(rows)
            finally:os.chdir(here)
    finally:os.chdir(here)
if __name__=='__main__':
    result=main('--local' in sys.argv)
    q=geometry()
    Path('results.json').write_text(json.dumps(result,allow_nan=False,indent=1)+'\n')
    for k,v in result['pairs'].items():
        projected=v['projected'];j=projected['samples'][-1]
        print(k,'ratio, focus floor, late bracket, age, delay',j['ratio'],projected['floor'],projected['late_bracket'],j['age'],j['delay'])
    print('R178 delivery',q['studies'][178][39.3])
