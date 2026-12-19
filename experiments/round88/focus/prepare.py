from jobs import *
if __name__=='__main__':
    a=[job(True,.16,s,u,m,n,t) for s,m,n,t in [(7.5,400,900,1120),(9.5,500,1000,1808)] for u in [.2,25,40,50,60,70,80,100]]
    Path('cases.json').write_text(json.dumps(a,indent=1)+'\n')
    print(a[0]['predicted'],a[8]['predicted'])
