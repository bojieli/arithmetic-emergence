from pathlib import Path
R=Path('../../round198/ledger')
s=(R/'ledger.cu').read_text()
s=s.replace('#include "spectral.cuh"','#include "spectral.cuh"\n#include "shadow.cuh"')
s=s.replace('History a={};Z*mid;double*filter;','History a={};Mid m;m.allocate(N);Z*mid=m.q;double*filter=m.s;Coeff coeff=coefficients(e[0]);')
s=s.replace('&a.s,&mid','&a.s').replace('&a.future,&filter','&a.future')
s=s.replace('a.s,mid','a.s').replace('a.future,filter','a.future')
s=s.replace('Detector D;', 'Buffer<ShadowA> shA;Buffer<ShadowM> shM;shA.alloc(nb,T+1);shM.alloc(nb,T+1);Detector D;')
s=s.replace('center<<<nb,256>>>(c,a,mid,filter,e[0]);','''pack<<<nb,256>>>(c,a,m,e[0]);
     if(c.full)angularG<true><<<nb,256>>>(c,a,m,coeff,shA.temp);
     else angularG<false><<<nb,256>>>(c,a,m,coeff,shA.temp);
     shA.finish(nb,t/stride);
     neutralG<<<nb,256>>>(c,a,m,coeff,shM.temp);
     shM.finish(nb,t/stride);''')
s=s.replace('ang.read();','shA.read();shM.read();ang.read();')
s=s.replace('for(double x:bounds)','for(double x:shA.host[t/stride].v)cout<<" "<<x;for(double x:shM.host[t/stride].v)cout<<" "<<x;\n      for(double x:bounds)')
s=s.replace('D.close();','D.close();m.close();')
Path('ledger.cu').write_text(s)
a=(R/'compile.py').read_text().replace("'spectral.cuh')","'spectral.cuh','shadow.cuh')").replace('r198','r231')
Path('compile.py').write_text(a)
a=(R/'acquire.py').read_text()
Path('acquire.py').write_text(a)
s=(R/'run.py').read_text().replace('len(t)==(40','len(t)==(47').replace('    sums=dict(','''    shadow=[t[29:36] for t in rows[::stride]]
    rows=[t[:29]+t[36:] if j%stride==0 else t for j,t in enumerate(rows)]
    sums=dict(''')
s=s.replace('            history.append(now)','''            sh=shadow[i//stride];factor=ds*h*h/4
            G=factor*(sh[1]+sh[5]);H=factor*sh[0]
            Free=factor*(sh[2]+sh[3]+sh[6])
            now.update(gradient=G,hessian=H,correction=G+H,pure=Free,
                 improved=now['centered']+G+H,wrong=now['centered']-G-H,expanded=now['averaged']+Free+G+H)
            history.append(now)''')
s=s.replace("('free','instant','centered','averaged')","('free','instant','centered','averaged','improved','wrong','expanded')")
s=s[:s.index('def evaluate(partial=False)')]
Path('scorebase.py').write_text(s)
