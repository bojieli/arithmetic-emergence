import subprocess,tempfile,pathlib,math,csv,io
root=pathlib.Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    exe=pathlib.Path(d)/'s'
    subprocess.run(['clang++','-std=c++17','-O3',str(root/'static.cpp'),'-o',str(exe)],check=True)
    src=subprocess.check_output([exe],text=True)
rows=[{k:float(x) for k,x in r.items()} for r in csv.DictReader(io.StringIO(src))]
assert len(rows)==92
comparison={}
for r in rows:
    m,n,t,R=[r[k] for k in ('type','N','t','R')]
    assert abs(r['mass']-1)<1e-11
    if m==2:
        z=math.pi*(t-r['target'])
        expected=1 if z==0 else (math.sin(z)/(n*math.sin(z/n)))**2
        assert abs(r['fidelity']-expected)<1e-10
    else:
        identity=(2*R if m==0 else R*(2*R+1)/(3*(R+1)))*t*t
        assert abs(r['mean'])<1e-8 and abs(r['second']-identity)<1e-5
        assert r['fidelity']<=identity/(t*t+identity)+1e-10
        key=(m,R,t)
        if key in comparison:assert abs(r['fidelity']-comparison[key])<1e-9
        comparison[key]=r['fidelity']
(root/'static.csv').write_text(src)
print(len(rows),'checks passed')
