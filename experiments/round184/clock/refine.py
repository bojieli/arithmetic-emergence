import json
exec(open('acquire.py').read().split('with tempfile')[0])
from predict import forecast
from score_helpers import age
with tempfile.TemporaryDirectory()as tmp:
    exe=Path(tmp)/'rest'
    sp.run(['c++','-O3','-std=c++17','rest.cpp','-o',exe],check=True)
    ref=json.load(open('cutref.json'))
    out=[]
    for label in ['36','48']:
        basis=sp.check_output([sys.executable,'basis.py','120',label,'--strict'])
        name=str(Path(tmp)/'fine')
        with open(name+'0.dat','wb')as f:sp.run([exe,label,'120','.4','.75','0','.4','.75'],input=basis,stdout=f,check=True)
        d=forecast(name,.4,.75,[z['k']for z in ref[label]])
        for z in ref[label]:
            p=d['data'][str(z['k'])];ages={k:age(a[-1],d['rest'])for k,a in p['phi'].items()}
            errs={k:abs(30-t-z['delay'])/z['delay']if t!=None else None for k,t in ages.items()}
            print(label,z['k'],errs,flush=True)
            out.append(dict(M=label,k=z['k'],errs=errs))
    json.dump(out,open('refined.json','w'),indent=1)
