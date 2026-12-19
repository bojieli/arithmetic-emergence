from run import *
def main():
 cases=rows(Path('cases.txt'))
 rows_out=[]
 for r in cases:
  if not Path('truth%d.txt'%int(r[0])).exists():continue
  a,m=raw(r);x,y=m['ratios']
  z=a[-1][0]
  w=[math.sqrt(-.05/(1.01*math.log(t))) for t in (x,y)]
  qw=[math.sqrt(-.05/(1.01*math.log(float('%.8g'%t)))) for t in (x,y)]
  rows_out.append(dict(i=int(r[0]),x=x,y=y,mean=(x+y)/2,contrast=x-y,peak=m['origin'],center=z[4],fixed_derivative=-z[5]*math.sqrt(1.3),widths=w,rounded_widths=qw))
  print(int(r[0]),(x+y)/2,x-y,m['origin'],z[4],-z[5]*math.sqrt(1.3))
 if len(rows_out)==8:
  print('worst width reconstruction error from rounded ratios',max(abs(w-u) for p in rows_out for w,u in zip(p['rounded_widths'],cases[p['i']][1:3])))
  Path('local.json').write_text(json.dumps(rows_out,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
