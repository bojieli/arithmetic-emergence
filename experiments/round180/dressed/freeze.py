from portable import *
entries=['portable.py','protocol.md','model.cu','config.py']
entries+=['score.py','evaluate.py','compare.py'] if (here/'score.py').exists() else ['analyze.py','timing.py']
if (here/'forecast.py').exists():entries+=['forecast.py']
paths=[here/x for x in entries]
for pat in ('*.bin','*.log','*.json'):paths.extend(sorted(here.glob(pat)))
paths.append(base/'round119/delayed/cases.py')
if (here/'score.py').exists():paths.extend(base/'round150/universality'/p for p in ['motion/launches.json','spectral/spectral.log','spectral/spectral.json'])
(here/'portable.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(base))+'\n' for p in paths))
