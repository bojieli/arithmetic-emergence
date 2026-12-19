import os,gzip,hashlib,tempfile
def verify(config):
    refs={};local={};stationary={};out={}
    for n,c in config.items():
        fine=c['d']==8;moving=bool(c['velocity'])
        a,stop=read(c,n,fine)
        assert not stop
        score=out[n]=dict(drift=max(abs(x['Q']/a[0]['Q']-1) for x in a))
        key=f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"
        if fine:
            s=json.loads(Path(n+'.spheres').read_text())
            raw=row_data(c,n,True)
            for t,v in s.items():
                a[int(t)]['paths']['charge'].update(v['charge'])
            est,line_data=extract(c,raw,'complex',linear,not moving)
            assert line_data!=None and len(s)==100
            for t,v in s.items():
                line_data[int(t)]['paths']['local'].update(v['complex'])
            score.update(estimate=est)
        if not moving:
            refs[key]=a
            if fine:local[key]=line_data;stationary[key]=prepare(c,raw)
            continue
        q=score['charge']=judge(c,refs[key],a,'charge',True)
        print(n,'charge',q['passes'],q['floor'],q['mean'],q['ratio'],q['accepted'])
        if fine:
            y=judge(c,local[key],line_data,'local',True)
            y.pop('resultant')
            blind=evaluate(c,raw,stationary[key])
            change=[]
            for g in (2j,-.4,exp(1.87j)*3.1):
                b=evaluate(c,raw,stationary[key],g)
                change.extend(abs(b[k]-blind[k])for k in ('speed','position','h'))
                for rule in ('blind','fixed'):
                    assert (b[rule]==None)==(blind[rule]==None)
                    if b[rule]:change.extend(abs(blind[rule][k]-b[rule][k])for k in ('ratio','relative','start'))
            score.update(local=y,phase=blind,gain_check=max(change))
            z=blind['blind']
            print(n,'local',y['passes'],y['floor'],y['mean'],y['ratio'],y['accepted'],'unknown phase',z['ratio'] if z else None,z['accepted'] if z else None,'offsets',blind['original_success'])
    return out
if __name__=='__main__':
    here=Path.cwd()
    for ln in Path('archive.sha256').read_text().splitlines():
        h,p=ln.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
    raw=json.loads(gzip.decompress(Path('data.gz').read_bytes()))
    config=json.loads(Path('cases.json').read_text())
    with tempfile.TemporaryDirectory()as td:
        os.chdir(td)
        for file,text in raw.items():
            assert Path(file).name==file
            Path(file).write_text(text)
        out=verify(config)
        os.chdir(here)
    Path('results.json').write_text(json.dumps(out,allow_nan=False,indent=1)+'\n')
