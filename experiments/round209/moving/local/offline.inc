def run(config,noise):
    out={};refs={}
    for name,c in config.items():
        free=c['d']==8
        d=row_data(c,name,free)
        if not c['velocity']:
            refs[c['d']]=prepare(c,d),d
        ref,rest=refs[c['d']]
        est,tr=extract(c,d,'complex',linear,not c['velocity'])
        assert tr
        if free:
            a=json.loads(Path(name+'.spheres').read_text())
            assert len(a)==100
            for t,w in a.items():tr[int(t)]['paths']['local'].update(w)
        if not c['velocity']:
            station=tr
            continue
        if noise:
            out[name]=experiment(name,c,d,ref)
            continue
        aligned=judge(c,station,tr,'local',True)
        aligned.pop('resultant')
        blind=evaluate(c,d,ref)
        assert blind['blind']
        gain_error=max(abs(evaluate(c,d,ref,k)['blind'][key]-blind['blind'][key])for k in (2j,-.4,exp(1.87j)*3.1)for key in ('ratio','relative','start'))
        fit=adversary(c,d,ref,rest)
        q=out[name]=dict(aligned=aligned,phase=blind,gain_error=gain_error,adversary=fit,
                     derivatives=differences(c,d,ref),covectors={})
        for method in ('canonical','difference'):
            q['covectors'][method]={}
            for which,b in (('line',0.),('bend',fit.get('bend'))):
                if b!=None:q['covectors'][method][which]=readings(c,d,ref,rest,b,method)
        print(name,'floor',aligned['floor'],'delay',blind['blind']['ratio'],'in band',blind['blind']['accepted'],'/99, local consistency',
             q['covectors']['canonical']['line'].get('all'),'/100, fitted endpoint',fit.get('modified',{}).get('endpoint'),
             'fitted relative count',fit.get('modified',{}).get('accepted'))
    return out
if __name__=='__main__':
    noise='noise'in sys.argv
    for row in Path('archive.sha256').read_text().splitlines():
        h,p=row.split();assert sha256(Path(p).read_bytes()).hexdigest()==h
    here=Path.cwd()
    raw=json.loads(gzip.decompress(Path('data.gz').read_bytes()))
    config=json.loads(Path('cases.json').read_text())
    res={}if noise else dict(ideal=predictions())
    with tempfile.TemporaryDirectory()as td:
        os.chdir(td)
        for p,t in raw.items():
            assert Path(p).name==p
            Path(p).write_text(t)
        res['measured']=run(config,noise)
        os.chdir(here)
    Path('noise.json'if noise else 'results.json').write_text(json.dumps(res,indent=1,allow_nan=False)+'\n')
