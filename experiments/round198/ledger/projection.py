from run import *
def project(c):
    h=.2/c['n'];n=c['n'];A=kin;B=pot;ds=h*h
    rows=[list(map(float,t.split()))[9:29] for t in file(c).read_text().splitlines()]
    w=.5*ds*n*n
    flux=fsum(.5*w*B*r[18] for r in rows[:-1])
    work=fsum(w*A*h*e[i%4]*r[15] for i,r in enumerate(rows[:-1]))
    periodic=fsum(w*r[16] for r in rows[:-1])
    energy=ds*(.5*A*rows[-1][10]+rows[-1][12])
    x=evaluate_case(c)
    q=x['history'][-1]
    return dict(index=c['index'],flux=flux,work=work,periodic=periodic,outer=energy,relative=abs(energy-flux-work-periodic)/x['E0'],
      fraction=ratio(flux,energy),direct=ratio(work,energy),uniform=q['uniform'],nonuniform=q['nonuniform'],total=q['uniform']+q['nonuniform'],
      projected=x['transport']['net'],resolved=x['transport']['outer'])
def evaluate_projection(partial):
    a=[project(c) for c in schedule() if (not partial or file(c).exists())]
    comparisons=[]
    for small,large in [(12,26),(14,27),(13,30),(15,31)]:
        if large<len(a):comparisons.append(dict(small=small,large=large,ratio={k:a[large][k]/a[small][k] for k in ['flux','work','outer','uniform','nonuniform','total','projected','resolved']}))
    return dict(rows=a,comparison=comparisons)
if __name__=='__main__':
    partial='--partial' in sys.argv
    d=evaluate_projection(partial)
    print('peak residual',max(r['relative'] for r in d['rows']))
    for x in d['comparison']:print(x)
    print('n=8',[(r['index'],r['fraction'],r['direct']) for r in d['rows'][18:22]])
    if not partial:Path('projection.json').write_text(json.dumps(d,allow_nan=False,indent=2)+'\n')
