from reduce import *
src=json.loads(Path('reference.json').read_text())['cases']
settings=json.loads(Path('previous.json').read_text())['cases']
lookup={(x['side'],x['index']):src[str(i)] for i,x in enumerate(settings) if x['scale']==4}
def main():
 z={(x['side'],x['index'],x['sub']):evaluate(i) for i,x in enumerate(design['cases'])}
 rows=[]
 for (side,j),y in lookup.items():
  for d,v in y.items():
   for k in ('full','blend'):
    scale=abs(lookup[side,0][d][k])
    x=v[k];a=z[side,j,8][int(d)][k]
    r=dict(side=side,index=j,d=int(d),law=k,original=x,half=a,flip=x*a<0,scale=scale,error=abs(a-x)/scale,estimate=4*abs(a-x)/(3*scale))
    if (side,j,16) in z:
     b=z[side,j,16][int(d)][k]
     r.update(quarter=b,second=abs(a-b)/scale,order=math.log2(abs((a-x)/(b-a))),quarter_flip=a*b<0)
    rows.append(r)
 w=[x['order'] for x in rows if 'order'in x and x['error']>1e-4]
 checks=dict(count=len(rows),maximum=max(x['error'] for x in rows),fails=sum(x['error']>=.005 for x in rows),flips=sum(x['flip'] or x.get('quarter_flip',False) for x in rows),estimate=max(x['estimate'] for x in rows))
 summary=dict(eligible=len(w),minimum=min(w),maximum=max(w),fails=sum(not 1.8<=x<=2.2 for x in w))
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(rows=rows,checks=checks,summary=summary),indent=2)+'\n')
if __name__=='__main__':main()
