from run import *
rows=json.loads(Path('results.json').read_text())
inputs=json.loads(Path('schedule.json').read_text())
out=[]
for i in range(0,len(rows),3):
    u=inputs[i]
    d={k:u[k] for k in ('i','N','n','gamma','eps')}
    for label in ('free','corrected'):
        x,a,b=[r[label] for r in rows[i:i+3]]
        if u['gamma']==0:
            d[label]=dict(free_peak=max(r['signal'] for r in (x,a,b)),maxraw=max(r['raw'] for r in (x,a,b)))
            continue
        ref=x['expected']
        j=max(range(8),key=lambda i:abs(x['predicted'][i]))
        e=[[(y-z)/ref for y,z in zip(v['paired'],v['predicted'])] for v in (a,b)]
        odd=[(m-n)/2 for m,n in zip(*e)];even=[(m+n)/2 for m,n in zip(*e)]
        base=next(k for k,t in enumerate(inputs) if all(t[q]==u[q] for q in ('n','N','gamma')) and not t['bg'])
        dev=max(peak(v*((1e-5/u['eps'])**3)-w for v,w in zip(rows[i+k][label]['paired'],rows[base+k][label]['paired'])) for k in range(3))/rows[base][label]['expected']
        d[label]=dict(vacuum=x['relerr'],pos=a['relerr'],neg=b['relerr'],odd=peak(odd),even=peak(even),odd_at_peak=odd[j],even_at_peak=even[j],dev=dev)
    out.append(d)
    print(i,u['N'],u['n'],u['gamma'],u['eps'],*[format(v,'.5g') for v in d['corrected'].values()])
Path('analysis.json').write_text(json.dumps(out,indent=2)+'\n')
