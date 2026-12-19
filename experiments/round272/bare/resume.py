from pathlib import Path
from acquire import cmd
import subprocess,time
primary=Path('raw.txt')
if not Path('part0.txt').exists():primary.rename('part0.txt')
files=sorted(Path('.').glob('part*.txt'))
for _ in range(5):
    records={}
    for p in files:
        rows=p.read_text().splitlines()
        for i in range(len(rows)//228):
            z=rows[228*i:228*(i+1)]
            j=int(z[0].split()[0]);assert all(len(s.split())==7 and int(s.split()[0])==j for s in z)
            assert z[-1].split()[4]=='131072'
            records[j]='\n'.join(z)+'\n'
    print('complete',len(records),flush=True)
    if len(records)==40:
        primary.write_text(''.join(records[k] for k in range(40)));break
    if time.gmtime().tm_hour>=3:raise RuntimeError('deadline')
    missing=''.join(s+'\n' for i,s in enumerate(Path('inputs.txt').read_text().splitlines()) if i not in records)
    p=Path('part%d.txt'%len(files));files.append(p)
    args=cmd();args[1:1]=['-o','ServerAliveInterval=20','-o','ServerAliveCountMax=6']
    with p.open('x') as f:
        result=subprocess.run(args,input=missing,stdout=f,text=True)
    if result.returncode not in (0,255):raise RuntimeError(result.returncode)
