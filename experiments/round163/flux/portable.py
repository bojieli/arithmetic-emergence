"""Verify and rescore a detached experiment folder with Python's standard library."""
import hashlib,json,math,pathlib,shutil,subprocess,sys,tempfile
Path=pathlib.Path
root=Path(__file__).resolve().parent
def check(a,b,path='root'):
    if isinstance(a,dict):
        assert type(a)==type(b) and a.keys()==b.keys(),path
        for k in a:check(a[k],b[k],path+'/'+k)
    elif isinstance(a,list):
        assert type(a)==type(b) and len(a)==len(b),path
        for i,(x,y) in enumerate(zip(a,b)):check(x,y,path+'/'+str(i))
    elif type(a)==float:
        assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-21),path
    else:assert a==b,path
with tempfile.TemporaryDirectory() as d:
    base=Path(d).resolve()
    work=base/'experiment'/'score';work.mkdir(parents=True)
    for m in ('protocol.sha256','scoring.sha256','data.sha256'):
        shutil.copyfile(root/m,work/m)
        for line in (root/m).read_text().splitlines():
            digest,name=line.split()
            src=root/name if not name.startswith('../') else root/'inputs'/Path(name).name
            dest=(work/name).resolve()
            assert base in dest.parents
            assert hashlib.sha256(src.read_bytes()).hexdigest()==digest,name
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(src,dest)
    subprocess.run([sys.executable,'run.py'],cwd=work,stdout=subprocess.DEVNULL,check=True)
    a=(work/'results.json').read_bytes()
    b=(root/'results.json').read_bytes()
    check(json.loads(a),json.loads(b))
    print('All protocol, scoring and data files verified.')
    print('Byte-identical results.' if a==b else 'Numerically equivalent results.')
