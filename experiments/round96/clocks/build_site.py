from pathlib import Path
p=Path('force.cu').read_text()
start=p.index('   t[12]=re*thin;')
end=p.index('\n',start)
p=p[:start]+'''   if(x==0 && y==0 && w==int(round(c.target*tick))){t[12]=a;t[13]=b;}'''+p[end:]
Path('site.cu').write_text(p)
p=Path('taylor.cu').read_text().replace('t[6]=a*thin*v.x;t[7]=a*thin*v.y;', '''if(x==0 && y==0 && w==int(round(c.target*tick))){t[6]=u[i+l*N].x;t[7]=u[i+l*N].y;}''')
p=p.replace('row.f[26]=a*thin*(z*v.x/.1225-k*v.y);row.f[27]=a*thin*(z*v.y/.1225+k*v.x);','row.f[26]=0;row.f[27]=0;')
Path('site_taylor.cu').write_text(p)
