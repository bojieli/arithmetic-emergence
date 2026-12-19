def synthetic():
    residuals=[]
    for t in range(4):
        for x in range(-2,3):
            for y in range(-2,3):
                u=complex(.4,-.3)*exp(.234j*(t-x+2*y))
                g=r if t in (1,2)else 1.
                field=[(-1)**(x+y+t)*B+g*(u*exp(2j*tau*(z-x*y)/5)).real for z in range(5)]
                residuals.append(abs(project(x,y,t,field)-u))
    assert max(residuals)<1e-12
    return max(residuals)
if __name__=='__main__':
    for line in (here/'archive.sha256').read_text().splitlines():
        h,p=line.split()
        assert hashlib.sha256((here/p).read_bytes()).hexdigest()==h
    config=json.loads(Path('cases.json').read_text())
    raw=json.loads(gzip.decompress(Path('data.gz').read_bytes()))
    raw.update(json.loads(gzip.decompress((here/'axial.gz').read_bytes())))
    check={};records={};out=dict(positive=synthetic(),widths=check,records=records)
    with tempfile.TemporaryDirectory()as tmp:
        os.chdir(tmp)
        for p,text in raw.items():
            assert Path(p).name==p
            Path(p).write_text(text)
        for n,c in config.items():
            free=c['d']==8
            d=row_data(c,n,free)
            h=c['h']
            if h not in check:check[h]=check_blanks(h)
            trial,test=load_tables(c,n,free)
            if not c['velocity']:
                ref=[stored(d,h,a['route'])for a in check[h]]
                library0=library([d[i]for i in range(270,421)],h)
                rest=d;rt=trial
            wires=[arrival(d,v,h,k['route'],rest)for k,v in zip(check[h],ref)]
            a=records[n]=dict(wires=wires,check=test)
            if not c['velocity']:
                assert all(q.get('error')=='stationary' for q in wires)
                continue
            regs=[exercise(library0,[d[j]for j in range(start,394)],h)for start in (294,304,314)]
            a['ages']=regs
            a['paths']=metrics(h,trial,rt,regs,wires,adversary(c,d,prepare(c,rest),rest))
            for i,q in enumerate(wires):
                z=a['paths'].get('wire'+str(i),{})
                print(n,i,q.get('ratio'),q.get('accepted',q.get('error')),'/',q.get('duration'),'floor',z.get('minimum'),'radius',z.get('sampled_radius'))
        os.chdir(here)
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
