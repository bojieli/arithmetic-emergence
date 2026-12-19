from pathlib import Path
s=Path('force.cu').read_text()
replacements=[
('   if(t%8==0){','   {'),
('t[5]=J*POT;t[6]=J*GW;t[7]=J*GX;', 'double power=a*a+b*b;t[5]=power;t[6]=power*cos(X);t[7]=power*sin(X);'),
('if(c.j==0)for(int off=0;off<8;off++){','if(false)for(int off=0;off<8;off++){'),
('if(c.j==0){initial(c.strength,bu,bp,bs);initial(-c.strength,cu,cp,cs);}',''),
('if(c.j==0){\n   double xx=', 'if(false){\n   double xx=')]
for a,b in replacements:
    assert s.count(a)==1
    s=s.replace(a,b)
Path('dense.cu').write_text(s)
