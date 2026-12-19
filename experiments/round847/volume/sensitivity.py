from score import *
rows=list(csv.DictReader(open('results.csv')))
for lo in ['40','60']:
    print('lo',lo)
    for k in modes[1:]:
        rr=[z for z in rows if z['k']==k and z['lo']==lo and z['tracker'] in core[:4]]
        for s in ['fixed','sqrt','fourth']:
            spread=lambda key:np.ptp([float(z[key])for z in rr])
            print(k,s,'kinetic',spread('vOnly_'+s),spread(s))
    for name in core+['mass','charge']:
        rr=[z for z in rows if z['lo']==lo and z['tracker']==name]
        print(name,'RMS fixed sqrt fourth linear exp reciprocal',*(f"{np.sqrt(np.mean([float(z[s])**2 for z in rr])):.8f}"for s in ['fixed','sqrt','fourth','linear','exp','reciprocal']))
