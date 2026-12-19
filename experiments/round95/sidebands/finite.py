from coefficient import *
import tempfile,subprocess
c=coefficient(True,tau/40)
s=' '.join(map(str,[*c['previous'],*c['cell']]))
with tempfile.TemporaryDirectory() as d:
    def launch(name,params):
        exe=Path(d)/name
        subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off',name+'.cc','-o',exe],check=True)
        return subprocess.check_output([exe],input=params,text=True).splitlines()
    w=launch('side','\n'.join(f'{a} {tau/42} {s}' for a in (80,100)))
    pred={(int(a),int(t)):float(x) for l in w for a,k,t,x,y in [l.split()]}
    results=[]
    for line in launch('finite',s):
        a,e,t,g=map(float,line.split())
        if t==0:continue
        p=pred[a,t];print(a,e,t,g,p,g/p-1)
        results.append(dict(a=a,e=e,t=t,measured=g,predicted=p,relative=g/p-1))
Path('finite.json').write_text(json.dumps(results,indent=1)+'\n')
