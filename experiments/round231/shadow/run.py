from scorebase import *
def evaluate(partial=False):
    verify()
    rows=[evaluate_case(c) for c in schedule() if not partial or file(c).exists()]
    orders=[];anchors=[]
    for x in rows:
        n=x['n'];g=x['group'];law=x['law'];q=x['q']
        if g=='anchor':
            k=6*int(log2(n))+(3 if law=='full' else 0)
            old=[list(map(float,t.split())) for t in Path('anchors/raw%d.txt'%k).read_text().splitlines()[::4*n]]
            assert len(old)==len(x['history'])
            err=0.
            for y,t in zip(x['history'],old):
                free=fsum(t[34:40]);centered=free+(.2/n)**2*sum(t[31:33])
                err=max(err,abs(free-y['free']),abs(centered-y['centered']))
            anchors.append(dict(index=x['index'],anchor=k,error=err/x['E0']))
        if g=='free':continue
        p=next((y for y in rows if y['group']==('primary' if g=='finer' else g) and y['law']==law and y['q']==q and y['n']*2==n),None)
        a=x['estimates'];new=a['improved']['excursion']
        x['gain']=a['centered']['excursion']/new
        x['sign']=a['wrong']['excursion']/new
        if p:
            x['exponents']={m:log2(p['estimates'][m]['vs_neutral']/a[m]['vs_neutral']) for m in ('centered','improved','wrong','expanded')}
            orders.append(dict(index=x['index'],prior=p['index'],group=g,n=n,q=q,law=law,exponents=x['exponents']))
    for x in rows:
        ctrl=next((y for y in rows if y['group']=='free' and y['n']==x['n']),None)
        if ctrl:x['control']=ratio(x['estimates']['improved']['relative'],ctrl['estimates']['free']['relative'])
    return dict(rows=rows,orders=orders,anchors=anchors,expected=len(schedule()))
if __name__=='__main__':
    partial='--partial' in sys.argv;d=evaluate(partial)
    for x in d['rows']:
        print(x['index'],x['group'],x['n'],x['q'],x['law'],*[format(t,'.4g') if t is not None else '-' for t in [x['estimates']['improved']['relative'],x['estimates']['improved']['vs_neutral'],x.get('gain'),x.get('sign'),x.get('exponents',{}).get('improved'),x.get('control')]])
    if not partial:Path('results.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
