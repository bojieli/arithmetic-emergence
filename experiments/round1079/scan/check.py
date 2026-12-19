from score import *
def check():
 rows=list(csv.DictReader(open('main.csv')))
 assert len(set((r['d'],r['dt'],r['q']) for r in rows))==len(rows)
 assert all(r['meanClear']=='True' for r in rows)
 def row(q,d,dt=.02):
    a,=[r for r in rows if r['q']==q and float(r['dt'])==dt and int(r['d'])==d]
    return a
 for q,d,k,y in [('l',60,'unitPct',2.44178952),('l',60,'jointPct',2.28910239),('l',200,'unitPct',-.35355775),('l',200,'jointPct',-.50248024),('m',120,'second',58.22277781),('m',120,'witness',53.99204457),('m',120,'wt903',.45026265),('m',200,'raw',9369.665443)]:
    x=float(row(q,d)[k])
    assert abs(x-y)<2e-6,(q,d,x,y)
 print('R1062/R1065/R1066/R1073 control replication passed.')
 print('First and second excesses sum to the whole deficit')
 for r in rows:
    assert abs(float(r['first'])+float(r['second'])-float(r['fixed'])+float(r['cap']))<1e-6
 print('width n unit + both halves every endpoint joint + both halves every endpoint')
 for d in sorted(set(int(r['d']) for r in rows)):
    z=[r for r in rows if float(r['dt'])==.02 and float(r['d'])==d]
    L=lambda a:max(float(r[a+'L']) for r in z)
    U=lambda a:min(float(r[a+'U']) for r in z)
    print(d,len(z),*[(max(L(a),L('late')),min(U(a),U('late'))) for a in ['unit','joint']])
 print('W ranking')
 z=sorted([(int(r['d']),float(r['unitPct'])) for r in rows if float(r['dt'])==.02 and r['q']=='l'])
 print(z,'monotone',np.all(np.diff([r[1] for r in z])<0))
 for r in rows:
    if r['dt']!='0.01':continue
    q=r['q'];d=int(r['d']);old=row(q,d)
    print(q,d,'dt change R36',*[k+'='+str(round(float(r[k])-float(old[k]),7)) for k in ('raw','fixed','unit','unitPct','jointPct','B','K','pre','post','rateFixed','rateUnit')])
    if q=='m' and d==80:
        diff=abs(float(r['second'])-float(old['second']))
        print('M80 change',diff,'positive',float(r['second'])>0,'below5',diff<5)
    if q=='m' and d==120:
        print('M midpoint witness',r['witnessOK'],r['witness'],r['second'],'pass',r['witnessOK']=='True' and float(r['witness'])>30 and abs(float(r['second'])-58.22)<10)
    if q=='m' and d==200:
        print('M200 opposite mean constraints',*[float(r[k]) for k in ('firstraw','firstH','secondraw','secondH')])
        for dt in [.02,.01]:
            u=proj(read(refpath(q,dt))[0],read(moving(q,d,dt))[0])
            a,b=u[[958,959]]-u[450]-e0*cap(d)/2
            p=a[1]/(a[1]-b[1])
            print('M200',dt,a,b,'weight',p,'combined',a[0]+(b[0]-a[0])*p,'bracket',0<=p<=1)
if __name__=='__main__':check()
