from pathlib import Path
s=Path('direct.cpp').read_text()
s=s.replace('const Graph&E){','const Graph&blend,double aFull){')
s=s.replace('for(int a=0;a<12;a++){\n     int l=E.Q','for(int law=0;law<2;law++)for(int a=0;a<12;a++){\n     const auto &E=law?bare:blend; double frac=law?aFull:1-aFull;\n     int l=E.Q')
s=s.replace('f+=E.weight','f+=frac*E.weight').replace('m+=.5*E.weight','m+=.5*frac*E.weight')
s=s.replace('d.law?blend:bare','blend,d.law/1000.')
assert 'double frac' in s and 'double aFull' in s
Path('mixed.cpp').write_text(s)
s=Path('input.txt').read_text().splitlines()
rows=[]
for l in s[1:]:
 x=l.split()
 if int(x[2])==0 and float(x[3])==.001:
  for f in (1,500):
   x[2]=str(f);rows.append(' '.join(x))
assert len(rows)==12
Path('mixed.in').write_text(s[0].rsplit(' ',1)[0]+' 12\n'+'\n'.join(rows)+'\n')
