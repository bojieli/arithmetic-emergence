from pathlib import Path
s=Path('../free.cu').read_text()
pairs=[('int probe;double source','int probe;double sv,source'),('(j&&c.bw!=0?0:c.v)','(j?c.sv:c.v)'),('>>c.bw>>c.v){','>>c.bw>>c.v>>c.sv){')]
for a,b in pairs:assert s.count(a)==1;s=s.replace(a,b)
Path('free.cu').write_text(s)
s=Path('../acquire.py').read_text().replace("c['bw'],c['v'],*","c['bw'],c['v'],c['sv'],*").replace('r133free','r133matrix').replace('22,27','22,37')
Path('acquire.py').write_text(s)
s=Path('../run.py').read_text().replace("c['v'] if c['comove'] else 0","c['sv']")
Path('one.py').write_text(s.split('def summary(rows):')[0])
s=Path('../prepare.py').read_text()
Path('base.py').write_text(s[:s.index('def designs():')]+s[s.index('class calibrator:'):s.index('def create(td):')])
