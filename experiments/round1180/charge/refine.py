from pathlib import Path
import sys
f=Path('dynamics.cpp').read_text()
k=int(sys.argv[1])
f=f.replace('L=256',f'L={256*k}').replace('h=.25;',f'h=.25/{k};')
f=f[:f.index('   for(double w:')]+f'''   for(int both:{{0,1}})for(int corr:{{0,1}}) run(mode,.5,both,corr,1,.025/{k});
 }}
}}
'''
Path(f'fine{k}.cpp').write_text(f)
