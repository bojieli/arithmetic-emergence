from pathlib import Path
for file in ['kg','plus','sphere','integral']:
    src=Path('../'+('' if file=='integral' else '../')+file+'.cpp').read_text()
    if file=='integral':
        src=src.replace('double wave,s,mu,mx,c2,mass,shift,x;', 'double wave,s,mu,mx,c2,mass,shift,x,blend;').replace('>>shift>>x){','>>shift>>x>>blend){').replace('))),ph);','))),(1-blend)*ph+blend*z*x);')
        assert 'blend*z*x' in src
    else:
        src=src.replace('>>sx0>>mx0;', '>>sx0>>mx0;double blend,mblend;cin>>blend>>mblend;')
        src=src.replace('30*hypot(mx0,sqrt(c2)*a)','(1-blend)*30*hypot(mx0,sqrt(c2)*a)').replace('30*hypot(mx0,c*a)','(1-blend)*30*hypot(mx0,c*a)').replace('30*hypot(mu,c*a)+linear*a','(1-blend)*(30*hypot(mu,c*a)+linear*a)')
        f='polar(1.,30*blend*sqrt(mblend*mblend+c2*(q[i]*q[i]+q[j]*q[j]+q[a]*q[a])))'
        if file=='kg':src=src.replace('*A[a];','*A[a]*'+f+';')
        if file=='plus':src=src.replace('Z f=A[a],','Z f=A[a]*'+f+',')
        if file=='sphere':src=src.replace('X[i]*X[j]*A[a],','X[i]*X[j]*A[a]*'+f+',')
        assert f in src
    Path(file+'.cpp').write_text(src)
s=Path('../search.py').read_text().replace("Path('../..').resolve()","Path('../../..').resolve()")
s=s.replace('s,mu,mx=params','s,mu,mx=.2,.9,.75').replace('    return c\n','    c["blend"]=params[0]\n    return c\n')
s=s.replace('k,*params,c2,mass,c[\'slope\'],x','k,.2,.9,.75,c2,mass,c[\'slope\'],x,*params')
s=s.replace("    with TemporaryDirectory() as td:",'''    import design,ball as balls
    sequence=lambda c:design.sequence(c)+[c['blend'],mass]
    balls.sequence=sequence
    with TemporaryDirectory() as td:''')
s=s.replace('(.10,.125,.15,.20)','(.10,.125,.175,.225)').replace("('../kg.cpp'","('kg.cpp'").replace("('../plus.cpp'","('plus.cpp'").replace("('../sphere.cpp'","('sphere.cpp'").replace('itertools.product((.14,.17,.20,.23),(.65,.80,.90,1.),(.65,.75))','[(b/8,) for b in range(-8,13)]')
Path('search.py').write_text(s)
