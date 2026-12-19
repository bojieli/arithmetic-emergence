from floquet import *
import subprocess,tempfile
def summarize():
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'probe'
        matrix=Path(td)/'matrix'
        sp=spectral(20,matrix)
        rows={}
        for line in (root/'projection_history.txt').read_text().splitlines():
            vals=line.split()
            k=tuple(map(int,vals[:4]))
            data=rows.setdefault(k,[])
            assert len(data)*120==int(vals[4])
            data.append(' '.join(vals[5:]))
        vals=[' '.join(map(str,sp['values'])),' '.join(map(str,sp['weight']))]
        for row in (root/'profiles.txt').read_text().splitlines():
            s,d,L,i,x,y,*_=row.split()
            key=tuple(map(int,[s,d,L,i]))
            w=profile(int(s)*int(L),int(s))['lam']
            K=1+2*sp['profile']['lam']+w
            assert len(rows[key])==11
            vals.append(' '.join([s,d,L,i,x,y,str(w),str(K)]))
            vals.extend(rows[key])
        subprocess.run(['c++','-O3','-std=c++17',str(root/'analyze_projection.cpp'),'-o',exe],check=True)
        out=subprocess.check_output([exe,matrix],text=True,input='\n'.join(vals)+'\n')
    result=[]
    for line in out.splitlines():
        vals=line.split()
        s,d,L,kind,t=map(int,vals[:5])
        q,A,total,*modes=map(float,vals[5:])
        measured=modes[::2];scalar=modes[1::2]
        proj,tangent=sum(measured),sum(scalar)
        if not t:
            ref=total;init=tangent
            block=dict(s=s,d=d,L=L,kind=kind,steps=[])
            result.append(block)
        def strongest(x):
            return [dict(j=i,D=sp['values'][i],share=x[i]/sum(x)) for i in sorted(range(len(x)),key=lambda i:-x[i])[:5]]
        row=dict(t=t,actual_A=A,separable_A=q,actual_gain=total/ref,scalar_gain=tangent/init,
                 projected_fraction=proj/total,strongest=strongest(measured),predicted=strongest(scalar))
        block['steps'].append(row)
        if t==1200:print(s,d,L,kind,'G %.5g/%.5g projected %.5g'%(total/ref,tangent/init,proj/total),[(x['j'],round(x['share'],3)) for x in row['strongest'][:3]],[(x['j'],round(x['share'],3)) for x in row['predicted'][:3]])
    (root/'projections.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':summarize()
