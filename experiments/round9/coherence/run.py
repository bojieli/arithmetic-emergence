from pathlib import Path
exec(Path('../modes/run.py').read_text().split('def experiment')[0])
results=[]
for sigma in (.02,.05,.1):
    r=random.Random(19751)
    n=10000
    counts=[0]*4
    for _ in range(n):
        p=r.randint(2,64);k=r.randrange(p)
        arrays=[[] for i in counts]
        for mode in [k,(k+1)%p]:
            signal=[(2**j*mode%p)/p for j in range(D)]
            length=[2*(2**(j//2)+2**((j+1)//2)) for j in range(D)]
            noise=[r.gauss(0,sigma)/tau for j in range(D)]
            shared=r.gauss(0,sigma)/tau
            for a,errors in zip(arrays,[[2*x for x in noise],[x*math.sqrt(l) for x,l in zip(noise,length)],[shared*l for l in length],[shared*2**j for j in range(D)]]):
                a.append(decode([(v+w)%1 for v,w in zip(signal,errors)]))
        for i,a in enumerate(arrays):counts[i]+=math.lcm(*a)==p
    results.append(dict(sigma=sigma,trials=n,fixed=counts[0],edge=counts[1],perimeter=counts[2],area=counts[3]))
print(results)
Path('results.json').write_text(json.dumps(results,indent=2)+'\n')
for rho in (0,.9,.99,.9999,1):
    r=random.Random(29189)
    score=0
    for _ in range(n):
        p=r.randint(2,64);k=r.randrange(p)
        # Common Gaussian area error cancels. Difference of remaining independent terms.
        bias=r.gauss(0,.05*math.sqrt(2*(1-rho)))
        phases=[(2**j*(1/p+bias/tau)+r.gauss(0,.05*math.sqrt(2))/tau)%1 for j in range(D)]
        score+=decode(phases)==p
    results.append(dict(rho=rho,correct=score,trials=n))
    print(rho,score)
Path('results.json').write_text(json.dumps(results,indent=2)+'\n')
