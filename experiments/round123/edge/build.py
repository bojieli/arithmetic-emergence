from pathlib import Path
import hashlib
for line in Path('baseline.sha256').read_text().splitlines():
    h,f=line.split()
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
def edit(name,repls,trim=None):
    txt=Path('baseline',name).read_text()
    if trim:txt=txt.split(trim)[0]
    for a,b in repls:
        assert a in txt,(name,a)
        txt=txt.replace(a,b)
    Path(name).write_text(txt)
common=[('struct Config{','struct Config{int mask;'),('cin>>c.gamma>>c.strength;', 'cin>>c.gamma>>c.strength>>c.mask;')]
init=[('double U=c.eps*c.cell[x%5]', 'double parity=(x+y+w)%2?-1.:1.,e1=c.mask&1?parity:1.,e2=c.mask&2?parity:1.;\n double U=e1*c.eps*c.cell[x%5]'),('P=c.eps*c.cell[x%5]', 'P=e1*c.eps*c.cell[x%5]'),('k0=c.eps*c.cell2[x%5]', 'k0=e2*c.eps*c.cell2[x%5]')]
edit('force.cu',common+init+[('double co=cos(k*z),si=sin(k*z);','if((c.mask&(1<<(r-1)))&&((x+y+w)&1))cell=-cell;\n   double co=cos(k*z),si=sin(k*z);')])
edit('overlap.cu',common+init)
edit('variation.cu',common+[
    ('double g=c.eps*c.cell[x%5]', 'double parity=(c.mask&(1<<(c.r-1)))&&((x+y+w)&1)?-1.:1.;\n double g=parity*c.eps*c.cell[x%5]'),
    ('for(int r=0;r<3;r++){\n    t[13','if((c.mask&(1<<(c.r-1)))&&((x+y+w)&1)){wide=-wide;thin=-thin;}\n   for(int r=0;r<3;r++){\n    t[13')])
edit('spread.cpp',[
    ('int id,N,r,steps;', 'int id,N,r,steps,high;'),
    ('cin>>id>>N>>r>>steps','cin>>id>>high>>N>>r>>steps'),
    ('mode.val+L[iw],x,','(high?12*(1+K)-mode.val-L[iw]:mode.val+L[iw]),x,')])
edit('launch.py',[
    ('r108local','r123edge'),
    ('c["gamma"],c["strength"]','c["gamma"],c["strength"],c["mask"]')],"if __name__")
edit('settings.py',[
    ('def settings():','def legacy():'),
    ('def triplets(c):',"def settings():return json.loads(Path('schedule.json').read_text())['cases']\ndef triplets(c):")],"if __name__")
edit('forecast.py',[
    ('def coefficients(r,q):','def coefficients(r,q,c):\n high=c["mask"] & (1<<(r-1))\n partner=lambda z:C-z if high else z'),
    ("l=d['base']+lam(q)","l=partner(d['base']+lam(q))"),
    ('angle(lapse.xy(r,dp)+lam(q))','angle(partner(lapse.xy(r,dp)+lam(q)))'),
    ('angle(lapse.xy(r,0)+lam(q))','angle(partner(lapse.xy(r,0)+lam(q)))'),
    ("omega=d['frequency']","omega=angle(l)/.8,high=bool(high)"),
    ("else c['q2'])","else c['q2'],c)"),
    ("nu=slope(phase(ref[key]))","nu=slope(phase(ref[key]))+(tau/1.6 if co['high'] else 0)")])
edit('run.py',[], 'def aggregate(rows):')
edit('variation_score.py',[("else c['q2'])","else c['q2'],c)")],"if __name__")
edit('overlap_score.py',[],"if __name__")
