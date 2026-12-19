def verify(raw):
    h=raw['h']
    refs={};quality={};results={}
    for key,channels in raw['stationary'].items():
        waves=[load_channel(q,h)for q in channels]
        chosen,power=select(waves,h)
        assert chosen==0
        refs[key],quality[key]=reference(waves[chosen],h,channels[chosen]['weights'])
    for n,rows in raw['records'].items():
        result=results[n]=dict(profile=n[0],case=n[1:],controls={})
        for pose,channels in rows.items():
            waves=[load_channel(q,h)for q in channels]
            chosen,power=select(waves,h)
            u=waves[chosen]
            candidates=choose_group(u,h,refs)
            best=choose(candidates)
            without=choose([q for q in candidates if q[1]!=n[0]])
            scores={k:test_channel(h,u,ref,quality[n[0]],channels[chosen]['weights'],power[chosen]) for k,ref in refs.items()}
            result['controls'][pose]=dict(selected=chosen,target=raw['targets'][pose],chosen=best,without_matched=without,candidates=candidates,scores=scores)
        z=result['controls']['origin']
        print(n,'selected',z['chosen'],'without matched',z['without_matched'],'joint verdicts',{k:q.get('joint',False) for k,q in z['scores'].items()})
    return results
