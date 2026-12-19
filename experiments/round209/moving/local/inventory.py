from enclosure import source
from inspect_local import *
from tempfile import TemporaryDirectory
import subprocess,time

def prefix():
    t=Path('../sphere.cpp').read_text()
    a=t.index(' array<int,5> center;');b=t.index(' V points',a)
    t=t[:a]+''' int start=-2*rad,end=2*rad;
  '''+t[b:]
    t=t.replace(' array<array<double,4>,5> totals{};',' vector<array<double,4>> totals(R+1);')
    a=t.index('     for(int id=0;id<5;id++)')
    b=t.index(' cout<<setprecision',a)
    t=t[:a]+'''     int lo=max(0,z-edge+rad),hi=min(R,z+edge+rad+1);
     assert(0<=lo&&lo<hi&&hi<=R);
     double v[]={norm(out.u),w,norm(out.p),max(0.,-w)};
     for(int k=0;k<4;k++){
       totals[lo][k]+=v[k];
       totals[hi][k]-=v[k];
     }
   }
 }
 for(int j=1;j<=R;j++)for(int k=0;k<4;k++)totals[j][k]+=totals[j-1][k];
 '''+t[b:]
    return t.replace('for(int j=0;j<5;j++){\n    auto t=totals[j];','for(int j=0;j<R;j++){\n    auto t=totals[j];').replace('cout<<center[j]', 'cout<<(j-rad)')
def reconstruct():
    with TemporaryDirectory()as td:
        code=Path(td)/'prefix.cpp';code.write_text(prefix())
        exe=td+'/prefix'
        subprocess.run(['c++','-O3','-std=c++17','-ffp-contract=fast',code,'-o',exe],check=True)
        for name,c in jobs(4).items():
            f=Path(name+'.axial')
            if f.exists()and len(f.read_text().splitlines())==100:continue
            raw=json.loads(Path(name+'.spheres').read_text())
            assert len(raw)==100
            times=read(c,'../'+name,True)[0]
            B=source(c['M'])
            tail=' '.join(map(str,sequence(c)[18:]))+'\n'+B
            lines=f.read_text().splitlines()if f.exists()else []
            start=time.monotonic()
            for j in range(294+len(lines),394):
                data=' '.join(map(str,standard(dict(c,steps=4*j))))+' '+tail
                rec=subprocess.check_output([exe],input=data,text=True).splitlines()
                err=max(abs(y/times[j][k]-1)for y,k in zip(map(float,rec[0].split()),'IQP'))
                assert err<1e-7
                values=[list(map(float,v.split()))for v in rec[1:]]
                assert [x[0]for x in values]==list(range(-160,161))
                diff=max(abs(values[160+int(row['center'])][a]-row[k])for row in raw[str(j)].values()for a,k in enumerate(('intensity','charge','momentum','negative'),1))
                assert diff<1e-7
                lines.append(json.dumps(dict(j=j,denom=err,diff=diff,sums=[z[1:3]for z in values]),allow_nan=False,separators=(',',':')))
                f.with_suffix('.work').write_text('\n'.join(lines)+'\n')
                f.with_suffix('.work').replace(f)
                if len(lines)in (1,2) or len(lines)%10==0:
                    print(name,j,len(lines),err,diff,round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':reconstruct()
