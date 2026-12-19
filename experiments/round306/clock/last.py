from detached import *
from concurrent.futures import ThreadPoolExecutor
def retrieve(name):
    gpu,folder,c,host,prefix,script=name
    h=Background(host,gpu,prefix)
    assert ssh(f'cd {h.dir} && cat pid\n',host).strip().isdigit()
    n=prefix.split('209')[-1]if host=='cloudml'else prefix[5:]
    part=folder/(n+'.part')
    if part.exists():part.rename(folder/(n+'.retired'))
    script.__globals__['subprocess']=h
    script(str(folder/n),c)
    h.clean()
def main():
    import acquire
    a=[]
    for g,n in [(2,'d8L26boostn200g32'),(3,'d8L26shiftp275g32')]:
        c=next(t for row in batches()for k,t in row if k==n)
        a.append((g,base,c,'cloudml2','clock'+n,runner(g,base/'clock.cu')))
    n='d4L60boostp350g32'
    a.append((3,blind,data.cases()[n],'cloudml','blind209'+n,acquire.run))
    with ThreadPoolExecutor(max_workers=3)as pool:list(pool.map(retrieve,a))
if __name__=='__main__':main()
