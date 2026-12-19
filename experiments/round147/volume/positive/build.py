from pathlib import Path
s=Path('../clock.cu').read_text()
s='#include <complex>\n#include <fstream>\n'+s
s=s.replace('Z{1.,r.alpha*r.h}*x+.02','x-r.h*p[i]+.02')
s=s.replace('int main(){',Path('velocity.inc').read_text()+'\nint main(){')
s=s.replace('init<<<blocks,256>>>(r,u,X,W);','init<<<blocks,256>>>(r,u,X,W);\n prepareMomentum(r,M,L,c2,amp,s,mu,k,linear,sx0,mx0,S,p);')
Path('clock.cu').write_text(s)
s=Path('../gpu.py').read_text().replace('from design import *','from settings import *').replace('/tmp/clock147.','/tmp/plus147.')
s=s.replace('    for name,c in rows.items():','''    if not compile_only:
        from ball import basis
        import base64,gzip
        blob=base64.encodebytes(gzip.compress(basis(next(iter(rows.values()))).encode())).decode()
        cmd+="base64 -d <<'CELL' | gzip -dc >cell.txt\\n"+blob+"CELL\\n"
    for name,c in rows.items():''')
s=s.replace("Path('clock.cu')","Path('clock.cu')")
Path('submit.py').write_text(s)
