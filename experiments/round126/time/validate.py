from evolve import *
rows=json.loads(Path('trajectory.json').read_text())
exact=[v for v in rows if v['d']in(1,8)and v['A']in(.01,.1) and v['delta']==1e-5]
req=''.join(' '.join(str(v[k])for k in ('d','charged','beta','m','delta'))+'\n'for v in exact)
with TemporaryDirectory()as tmp:
 exe=tmp+'/scalar'
 subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','scalar.cpp','-o',exe],check=True)
 lines=subprocess.check_output([exe],text=True,input=req).splitlines()
assert len(lines)==len(exact)
cmp=[]
for v,line in zip(exact,lines):
 a=list(map(float,line.split()))
 assert len(a)==250
 err=max(abs(y-z)for y,z in zip(a,v['trace'][1:]))
 cmp.append([v['d'],v['law'],v['A'],v['charged'],v['beta'],err,err*v['d']/v['delta']])
print(len(cmp),max(x[-2]for x in cmp),max(x[-1]for x in cmp))
Path('validation.json').write_text(json.dumps(cmp))
