from pathlib import Path
s=Path('../../round1278/clock/clock.cpp').read_text().replace('T+86','T+86*W/16')
s=s.replace('charge24");','charge24,scaled");').replace('global=0,inside=0','global=0,inside=0,scaled=0')
s=s.replace('  L+=H*weight','  scaled+=H*clamp((1.5*W-r)/h+.5,0.,1.)+(r<1.5*W?I:0);\n  L+=H*weight')
s=s.replace(r'%.17g\n",t',r'%.17g,%.17g\n",t').replace('inside*h/5);','inside*h/5,scaled*h/25);')
Path('dilate.cpp').write_text(s)
