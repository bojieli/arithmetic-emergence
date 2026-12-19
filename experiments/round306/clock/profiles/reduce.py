from score import *
sys.path.insert(0,str(base))
from bundle import source,part,subset,archive
def build(d,L):
    name=f'd{d}L{L}'
    full=json.loads((root/(name+'.json')).read_text())
    h=.2/d
    raw=dict(h=h,targets={p:o[1]%5 for p,o in zip(poses,offsets)},stationary={},records={})
    for key in full['profiles']:
        n=next(iter(cases_for(key,d,L)))
        tile=decode_file(files(key,n+'.bin'),h)[0]
        raw['stationary'][key]=[subset(h,tile,i,True)for i in range(8)]
    for k,row in full['records'].items():
        tiles=decode_file(files(row['profile'],row['case']+'.bin'),h)
        raw['records'][k]={p:[subset(h,z,i,False)for i in range(8)]for p,z in zip(poses,tiles) if p in ('origin','y','far')}
    f=root/('portable'+name)
    src=source()+part('data.py','def location','def library_at')+part(root/'score.py','def choose_group','def score_set')+part(prior/'offline.inc','def load_channel','def verify')+(root/'offline.inc').read_text()
    tail=(prior/'offline.inc').read_text()
    out=archive(f,raw,src+tail[tail.index('if __name__'):],root/'protocol.md')
    assert out.keys()==full['records'].keys()
    for n,entry in out.items():
        for p,row in entry['controls'].items():
            assert row==full['records'][n]['controls'][p],(n,p)
    (f/'README.md').write_text('''# Profile transfer replay

Run `sh replay.sh` here with Python 3. Input samples retain the full pilot, later brackets and concentration measurements needed by the fixed detector. Geometry '''+name+''', poses origin, y and far. The waveform profile label is used for the paired concentration test and withholding one calibration. The blind choice uses only the initial measurement and stationary reference bank. A missing or tied choice counts as a failure. See volume.md and register.md. This package recalculates timing and profile choice from archived observations. It does not generate new field trajectories.
''')
    import shutil,subprocess,hashlib
    for k in ('ambiguity.md','ambiguity.py'):shutil.copy(root/k,f/k)
    with (f/'replay.sh').open('a')as fd:fd.write('python3 ambiguity.py\n')
    archive_files=sorted(p for p in f.iterdir()if p.name not in ('README.md','results.json','gauge.json','ambiguity.json','archive.sha256')and p.is_file())
    (f/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in archive_files))
    subprocess.run(['sh','replay.sh'],cwd=f,check=True,stdout=subprocess.DEVNULL)
    print(name,'cases',len(out),'profiles',list(full['profiles']),'bytes',(f/'samples.gz').stat().st_size)
if __name__=='__main__':
    for d,L in panels:
        if f'd{d}L{L}'in sys.argv:build(d,L)
