from portable import *
paths=[here/f for f in ['portable.py','config.py','score.py','evaluate.py','protocol.md','even.md','model.cu','fit.json','bounds.json','summary.json']]
paths.extend([here.parent/'motion/launches.json',base/'round119/delayed/cases.py'])
for k in ('original','spectral'):paths.extend(here/(k+s) for s in ('.bin','.log','.json','-raw.json'))
(here/'portable.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(base))+'\n' for p in paths))
