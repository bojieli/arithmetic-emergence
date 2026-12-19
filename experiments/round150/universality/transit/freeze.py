from portable import *
paths=[here/f for f in ['portable.py','config.py','timing.py','analyze.py','protocol.md','model.cu','prediction.json','summary.json','finite.py','finite.json']]
paths.append(base/'round119/delayed/cases.py')
for k in ('main','large','halfsource','reverse','off','weak'):paths.extend(here/(k+s) for s in ('.bin','.log','.json'))
(here/'portable.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(base))+'\n' for p in paths))
