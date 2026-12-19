from variation import *
def channel(c,d,i,x,method):
    h=c['h'];z=x/h
    def U(t):return cubic(d[t][0],z)
    u=U(i);j=floor(z)
    def derivative(s,f):
        return (f(-2)-8*f(-1)+8*f(1)-f(2))/(12*s)
    grad=cubic({n:derivative(h,lambda j:d[i][0][n+j])for n in range(j-1,j+3)},z)
    w=(cubic(d[i][1],z)if method=='canonical'else derivative(.1,lambda j:U(i+j)))
    return -(w/u).imag,-(grad/u).imag
def readings(c,d,ref,rest,bend,method):
    e=estimate('complex',c['h'],*d[294][:2])
    if 'fail'in e:return e
    x0=e['x'];v=e['v']
    b=bend if v>=0 else -bend
    positions=[x0+v*j/10+b*f for j,f in enumerate(F['bend'])]
    velocity=[v+pi*b/9.9*cos(pi*j/99)for j in range(100)]
    if max(map(abs,positions))>4:return dict(fail='aperture')
    m=measured(c,d,ref,positions,linear)
    if not m.get('blind'):return dict(fail='phase')
    guess=cross(H(x0,d[294],c['h']),ref['H'])
    assert len(guess)==1
    values={i:channel(c,rest,i,0.,method)[0]for i in range(272,419)}
    rows=[]
    for j,(x,w,a)in enumerate(zip(positions,velocity,m['blind'])):
        if abs(w)>=speed or not w:return dict(fail='velocity')
        age=guess[0][0]+a
        if age<27.2 or age>=41.8:return dict(fail='clock calibration')
        y=linear(values,age*10)
        ft,fx=channel(c,d,294+j,x,method)
        if ft<=0 or y<=0 or ft*ft<=c2*fx*fx:return dict(fail='covector')
        at,ax=ft/y,fx/y
        r=1/sqrt(1-w*w/c2)
        rows.append([(at-r)/(r-1),(c2*ax+r*w)/(r*w),(sqrt(at*at-c2*ax*ax)-1)/(r-1)])
    maxnorm=[max(map(abs,z))for z in zip(*rows)]
    scores=[sum(abs(x)<=.05 for x in z)for z in zip(*rows)]
    joint=sum(max(map(abs,z))<=.05 for z in rows)
    return dict(v=v,x=x0,bend=b,peak=maxnorm,acceptable=scores,all=joint,history=rows)
def assess(label):
    direct=label in ('active','direct')
    groups=([jobs(j)for j in range(4)]if label=='direct' else [small(4)]if label=='active' else [small(d)for d in (2,4,8)]+[jobs(4)])
    data=json.loads(Path('variation'+label+'.json').read_text())
    out={};references={}
    for cases in groups:
        for n,c in cases.items():
            if not direct and c['gamma']:continue
            if direct and not Path(n+'.txt').exists():continue
            if c['velocity']and n not in data:continue
            d=row_data(c,n,not direct)
            if not c['velocity']:
                references[n]=prepare(c,d),d;continue
            ref,rest=references[f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"]
            cases=out[n]={}
            for shape,bend in (('straight',0.),('fit',data[n].get('adversary',{}).get('bend'))):
                if bend==None:continue
                row=cases[shape]={}
                for method in ('canonical','difference'):
                    result=row[method]=readings(c,d,ref,rest,bend,method)
                    print(n,shape,method,[round(x,5)for x in result.get('peak',[])],result.get('all'),result.get('fail',''))
    return out
if __name__=='__main__':
    for label in sys.argv[1:]:
        Path('covector'+label+'.json').write_text(json.dumps(assess(label),allow_nan=False,indent=1)+'\n')
