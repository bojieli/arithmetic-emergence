from simulate import *
import csv
def data(path):return np.genfromtxt(path,delimiter=',',names=True)
channels='ar ai br bi mean'.split()
for f in sorted(Path('data').glob('*.csv')):
    h,d,k,b=f.stem.split('_')
    a=data(f)
    orig=data(old/f)
    first=max(abs(a[n][0]-orig[n][0]) for n in channels+'dar dai dbr dbi'.split())
    assert first<1e-10
    drift=max(abs(a['total']/a['total'][0]-1))
    err=None
    if b=='0' and d=='4':
        ref=data(release/f'{k}_{h}_feedback.csv')
        err=max(max(abs(a[n][:len(ref)]-ref[n])) for n in channels+['inner','non'])
        dt=a['total'][:len(ref)]-ref['total']
        assert err<1e-8 and max(abs(dt-dt[0]))<1e-8,err
    print(f.stem,first,drift,err)
for source in [old,Path('.')]:
    rows=[r for r in csv.DictReader(open(source/'scores.csv')) if float(r['h'])>=.5]
    for kind in ['ground','gauss']:
        for method in ['positive','raw']:
            for w in ['0','480']:
                z=[r for r in rows if r['kind']==kind and r['method']==method and r['start']==w]
                assert len(z)==6
                p=np.array([float(r['peak']) for r in z])
                ages=np.array([max(abs(float(r['age1'])),abs(float(r['age2']))) for r in z])
                print(source.name,kind,method,w,round(p.min(),3),round(p.max(),3),round(ages.min(),6),round(ages.max(),6),sum((p<=500)&(ages<=.05)))
                if w=='480' and method=='positive':
                    for j,r in enumerate(z):print(kind,r['h'],r['div'],r['b'],round(p[j],3),round(float(r['age1']),6),round(float(r['age2']),6))
