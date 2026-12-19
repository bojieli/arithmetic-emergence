from run import *
def compute():
    s=Path('calibrate.cpp').read_text()
    s=s.replace('double k=K/(n*n)','long double net=0.,energy=0.,negative=0.;\n  double k=K/(n*n)')
    start=s.index('      vector<Z> a=z,b=p;')
    end=s.index('  double sx=0.',start)
    s=s[:start]+'''      for(int j=0;j<=2*R;j++){
        Op m=block(mode.val+L[j],1);
        double theta=acos((m.a+m.d)/2);
        Z v=(polar(1.,-theta)-m.a)/m.b;
        double A=mode.weight*v.imag()/dx,omega=theta/(4*dx);
        assert(A>=0 && isfinite(omega));
        Z cp=(p[j]-conj(v)*z[j])/(v-conj(v)),cm=z[j]-cp;
        net+=A*(norm(cp)-norm(cm));
        energy+=A*omega*(norm(cp)+norm(cm));
        negative+=A*omega*norm(cm);
      }
    }
  }
  cout<<net<<" "<<energy<<" "<<negative<<endl;
 }
}
'''
    with tempfile.TemporaryDirectory() as tmp:
        src=Path(tmp,'energy.cpp');src.write_text(s)
        binary=tmp+'/energy'
        subprocess.run(['c++','-std=c++17','-O3',str(src),'-o',binary],check=True)
        args=[[K,*f]]
        for c in schedule():
            for t in c['modes']:
                for R in [18,22]:
                    args.append([c['n'],t['r'],c['M'],c['W'],c['T'],R,c['width'],t['k'],t['velocity'],*t['prev'],*t['cell']])
        result=subprocess.run([binary],input=''.join(' '.join(map(str,row))+'\n' for row in args),capture_output=True,text=True,check=True)
    it=iter(result.stdout.splitlines());out={}
    for c in schedule():
        for t in c['modes']:
            a,b=[list(map(float,next(it).split())) for _ in range(2)]
            out[c['index'],t['r']]=dict(action=b[0]*c['amp']**2,energy=b[1]*c['amp']**2,negative=b[2]/b[1],scale=t['omega']*b[0]/b[1],truncation=max(abs(x/y-1) for x,y in zip(a[:2],b[:2])))
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    results=evaluate(True) if partial else json.loads(Path('results.json').read_text())
    entries=compute()
    rows=[]
    for r in results['rows']:
        i=r['index'];b=int(r['law']=='full')
        row=list(map(float,Path(f'raw{i}_{b}.txt').read_text().splitlines()[0].split()))
        for j,m in enumerate(r['components']):
            q=entries[i,j+1]
            new=q['scale']*m['obs']['impulse']
            rows.append(dict(index=i,law=r['law'],r=j+1,n=r['n'],beta=r['beta'],group=r['group'],**q,relative_action=abs(q['action']/row[4+12*j]-1),impulse=new,ratio=new/g,limit_error=abs(m['preds'][r['law']]['impulse']/new-1)))
    a=[r for r in rows if r['group']=='primary']
    summary=dict(scale=span([r['scale'] for r in a]),action=max(r['relative_action'] for r in rows),truncation=max(r['truncation'] for r in rows),negative=span([r['negative'] for r in a]))
    for law in ['blend','full']:
        summary[law]=dict(error=max(r['limit_error'] for r in a if r['law']==law),fast=span([r['ratio'] for r in a if r['law']==law and r['n']==8 and r['beta']==.8]))
    print(summary)
    if not partial:
        Path('energy.json').write_text(json.dumps(dict(rows=rows,summary=summary),indent=2,allow_nan=False)+'\n')
