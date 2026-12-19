from base import *
settings={'small':(520,1),'medium':(1040,2),'fine':(1560,3)}
def records(key):
 return [(m,r) for m in ((1,2,0) if key!='medium' else (1,0)) for r in (1,2)]
if __name__=='__main__':
 key=sys.argv[1];n,d=settings[key];re,im,v=prep(d)
 print(n,d)
 print(len(records(key)),re,im,*v,*(a for tag in records(key) for a in tag))
