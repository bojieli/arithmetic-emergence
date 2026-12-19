from pathlib import Path
p=Path('original.cu').read_text()
p=p.replace('int m,n,steps,r,ramp','double scale; int m,n,steps,r,ramp')
p=p.replace('double norm,double*u','double norm,double scale,double*u').replace('r2<=64?exp(-r2/5.12)','r2<=64*scale*scale?exp(-r2/(5.12*scale*scale))')
p=p.replace('S=1.6,C2','S=1.6*c.scale,C2')
p=p.replace('  c.n=c.m;','  c.n=c.m;c.scale=c.width/9.6;')
p=p.replace('=-40;','=-50;').replace('<=40;','<=50;').replace('if(q<=64)norm+=.008*exp(-q/5.12);','if(q<=64*c.scale*c.scale)norm+=.008*exp(-q/(5.12*c.scale*c.scale));')
p=p.replace('c.j,norm,bu,bp,bs','c.j,norm,c.scale,bu,bp,bs')
Path('force.cu').write_text(p)
