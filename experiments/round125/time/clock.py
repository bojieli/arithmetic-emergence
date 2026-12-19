from pathlib import Path
import subprocess,json,tempfile
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/clocks'
 subprocess.run(['c++','-std=c++17','-ffp-contract=off','-O3','clock.cpp','-o',exe],check=True)
 raw=subprocess.check_output([exe],text=True)
ref={(x['d'],x['r'],x['phi'],x['beta']):x['modes']['0'][1]for x in json.loads(Path('spectra.json').read_text())if not x['static']and x['gamma']}
data=[list(map(float,row.split())) for row in raw.splitlines()]
lookup={(d,r,f,b,a):w for d,r,f,b,a,w in data}
rows=[]
for d,r,f,b,a,w in data:
 val=ref[d,r,f,b]
 rows.append(dict(d=d,r=r,phi=f,beta=b,amp=a,expected=val,measured=w,error=abs(w-val),ratio=w/lookup[d,r,0,b,a]))
for amp in (1e-4,1e-5):print(amp,max(row['error']for row in rows if row['amp']==amp))
Path('clock.json').write_text(json.dumps(rows,indent=1))
