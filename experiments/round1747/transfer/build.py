from pathlib import Path
import json
base=Path('../../round1745/transfer')
cert=json.loads(Path('../../round1746/rotation/certificate.json').read_text())
coeff={(site,d):cert[site+str(d)]['c'] for site in ['core','sensor'] for d in [0,1130,4520]}
s=(base/'remote.py').read_text()
s='coeff='+repr(coeff)+'\n'+s[s.index('def incident'):]
s=s.replace('for tau in [144,1130,4520]:','for tau in [144]:').replace('  traces.append','''  bank={0:f}
  for damp in (1130,4520):
   p=np.exp((Y-Y[:1])*(1/damp-2j*np.pi/1130))
   z=np.stack([integral(p*a)/p for a in (d,b)],axis=2)
   bank[damp]=np.concatenate([f,z.real,z.imag],axis=2)
  f=bank
  traces.append''').replace('for n in [4,6,10]:','for n in [0,1130,4520]:').replace(' if n else np.zeros((2,0))','').replace('f[:,:,:n]*c','f[n]*c')
Path('remote.py').write_text(s)
s=(base/'score.py').read_text().replace('1744/memory','1746/rotation').replace('for n,keys in [(4,[]),(6,[144]),(10,[144,1130,4520])]:','for n in [0,1130,4520]:').replace('str(keys)','str(n)').replace('   print(f.parts','''   if f.parts[1]=='1726' and f.stem=='1.25_0.5_0.125_1_1_4401':
    train.setdefault(site+str(n),[]).extend(rows[1:])
   print(f.parts''').replace('len(g)==8','len(g)==12')
Path('score.py').write_text(s)
