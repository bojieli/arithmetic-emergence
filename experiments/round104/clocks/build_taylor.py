from pathlib import Path
p=Path('old_taylor.cu').read_text()
p=p.replace('double norm,double*src','double norm,double scale,double*src').replace('r2<=64?exp(-r2/5.12)','r2<=64*scale*scale?exp(-r2/(5.12*scale*scale))')
p=p.replace('  double norm=0.;','  double norm=0.,scale=c.width/9.6;')
p=p.replace('=-40;','=-50;').replace('<=40;','<=50;').replace('if(q<=64)norm+=.008*exp(-q/5.12);','if(q<=64*scale*scale)norm+=.008*exp(-q/(5.12*scale*scale));')
p=p.replace('n,c.j,norm,bs','n,c.j,norm,scale,bs')
Path('taylor.cu').write_text(p)
