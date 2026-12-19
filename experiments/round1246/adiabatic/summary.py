from generate import *
import csv
with open('scores.csv') as f:rows=list(csv.DictReader(f))
def filt(rows,**kwargs):
 return [r for r in rows if all(r[k]==str(v) for k,v in kwargs.items())]
def peak(rs,*keys):
 return max(abs(float(r[k])) for k in keys for r in rs)
def low(rs,*keys):
 return min(float(r[k]) for k in keys for r in rs)
def count(rs):return sum(int(r['ok']) for r in rs)
print('kind projection duration post(.25,.5,1) peak-age(.25,.5,1) early late common-short common-long full first_age_until_return retention min_rest successes_post successes_all cases=6')
for k in ('ground','gauss'):
 for method in ('positive','raw'):
    prevpeak=prevage=None
    for d in ramps:
        rs=filt(rows,k=k,method=method,d=d)
        post=filt(rs,tag='post')
        full=filt(rs,tag='all')
        fine=filt(rs,h=.25)
        f=lambda tag:peak(filt(fine,tag=tag),'peak')
        print(k,method,d,*[round(peak(filt(post,h=h),key),4) for key in ['peak','offset'] for h in [.25,.5,1]],*[round(f(tag),1) for tag in ['early','late','same','tail','all']],round(peak(fine,'return0','return1'),5),round(low(full,'ret'),5),round(low(full,'restLaunch','restCurrent'),5),count(post),count(full))
print('fine grid results by sign')
for k in ('ground','gauss'):
 for b in (.02,-.02):
    for method in ('positive','raw'):
        rs=filt(rows,k=k,b=b,method=method,h=.25,tag='post')
        print(k,b,method,*[tuple(round(float(r[j]),4) for j in ('peak','age0','age1')) for r in rs])
