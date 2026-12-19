from validate import *
def weight(row):
    a=1+.04*m.f(1)[0];s=v=0.
    for k,x,y,_,_ in row:
        l,_,T=m.symbols(k*step,n)
        _,_,V=m.eig(k*step,n,1)
        w=l*T*T*(x*x+y*y)
        s+=w*sum(r*abs(t)**2 for r,t in zip((1,a,a,1),V))/4
        v+=w
    return s/v
def summarize_finite(i,rows,plans):
    plan=next(d for d in plans if d['case']==int(i));g=weight(plan['rows'][0])
    z=dict(beta_star=g)
    for tag,keep in [('a',lambda j:j==0),('b',lambda j:j==1),('c',lambda j:j>1)]:
        pick=[x for x in rows if keep(x['row'])]
        common=[r['total']+(beta-1)*r['potential'] for r in pick]
        revised=[r['total']+(g-1)*r['potential'] for r in pick]
        q=st.mean(r['q'] for r in pick)
        z[tag]=dict(common=st.mean(common),weighted=st.mean(revised),mean_abs_common=st.mean(map(abs,common)),
                    mean_abs_weighted=st.mean(map(abs,revised)),q=q,gain=abs(st.mean(common)/st.mean(revised)) if st.mean(revised) else None)
    return z
if __name__=='__main__':
    curves=Path('curves.jsonl')
    if curves.exists():
        summary={i:[] for i in summary}
        for line in curves.open():
            r=json.loads(line)
            if r['P']==32768:summary[str(r['case'])].append(r)
    plans=json.load(open('plan.json'))
    out={i:summarize_finite(i,rows,plans) for i,rows in summary.items()}
    for i,z in out.items():print(i,z['beta_star'],z['a']['weighted'],z['a']['gain'])
    json.dump(out,open('finite_results.json' if curves.exists() else 'finite_predictions.json','w'),indent=1)
