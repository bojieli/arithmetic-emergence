from pathlib import Path
s=Path('base.cpp').read_text()
s=s.replace('for(int i:{n+1,2*n-1})','for(int i:{n+1,2*n-1,n+2})')
s=s.replace('{1,8,32}', '{1,8,16,19,32}')
s=s.replace('if(n==65&&string','if((d==16||d==19)&&tag!="01234"&&tag!="01001")continue;\n   if(n==65&&string')
s=s.replace('for(double A:{.001,-.001,.1,-.1})','for(double A:{.001,-.001,.1,-.1,1.e-7})')
Path('point.cpp').write_text(s)
