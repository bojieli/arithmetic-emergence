from run import *
def diagnostic(data):
    out=[]
    for plan in json.loads(Path('precision.json').read_text()):
        n=plan['n']
        for k,pred in enumerate(plan['offset']):
            for i in (1,0,2,3):
                a=[x for x in data if x['n']==n and x['k']==k and x['i']==i]
                if not a:continue
                for r in a:
                    d=[math.remainder(t-h,2*math.pi) for t,h in zip(r['delta'],pred)]
                    out.append(dict(n=n,i=i,k=k,j=r['j'],offset=pred[-1],observed=r['end'],err=r['err'],scale=r['scale'],
                                    abspeak=peak(d),corrected=peak(d)/r['scale'],corrected_endpoint=d[-1]))
                g=out[-len(a):]
                print(n,k,i,*[format(y,'.5g') for y in [pred[-1],a[3]['end'],max(x['err'] for x in g),max(x['corrected'] for x in g),max(x['abspeak'] for x in g)]])
    return out
if __name__=='__main__':
    if '--partial' in sys.argv:diagnostic(analyze(6,True)+analyze(7,True))
    else:
        u=diagnostic(json.loads(Path('results.json').read_text()));assert len(u)==384
        Path('corrected.json').write_text(json.dumps(u,indent=2,allow_nan=False)+'\n')
