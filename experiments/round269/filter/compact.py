from itertools import product
def representative(p,limit):
    groups={}
    for x in product(range(7),repeat=3):
        groups.setdefault(tuple(i%5 for i in x),[]).append(x)
    def find(stack,remaining):
        if not remaining:return stack
        group=min(remaining,key=lambda a:len(remaining[a]))
        for x in remaining[group]:
            r={}
            for g,opts in remaining.items():
                if g==group:continue
                sub=[y for y in opts if sum(abs(i-j)**p for i,j in zip(y,x))<=limit]
                if not sub:break
                r[g]=sub
            else:
                q=find(stack+[x],r)
                if q:return q
    return find([],groups)
if __name__=='__main__':
    for p,limit in [(1,11),(2,47)]:
        r=representative(p,limit)
        print(limit,r and len(r))
        if r:print(set(r)-set(product(range(5),repeat=3)))
