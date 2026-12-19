import csv
def read(name):return list(csv.DictReader(open(name+'.csv')))
rows=read('scores')
for end in ['200','240']:
    print('end cap detector N slips .25fails countErrors maxdrift maxabsEndErr worstCase')
    for g in ['5','1','7','10','18']:
        for method in ['neutralRemoved','plane','affine','raw','chord']:
            r=[z for z in rows if z['cap']==g and z['end']==end and z['method']==method]
            if not r:continue
            worst=max(r,key=lambda z:float(z['maxdrift']))
            print(end,g,method,*[sum(int(z[k])for z in r)for k in 'N nslip nfail nwrong'.split()],round(float(worst['maxdrift']),5),round(max(abs(float(z[k]))for z in r for k in ['minend','maxend']),5),worst['tag'])
print('tag end primary plane affine raw chord, worst')
for z in rows:
    if z['cap']=='5' and z['method']=='neutralRemoved':
        print(z['tag'],z['end'],*[round(float(x['maxdrift']),4)for x in rows if x['tag']==z['tag'] and x['end']==z['end'] and x['cap']=='5'])
for end in ['200','240']:
    for method in ['neutralRemoved','raw']:
        for g in range(1,11):
            r=[z for z in read('bounds') if z['cap']==str(g) and z['end']==end and z['method']==method]
            w=max(r,key=lambda z:float(z['peak']))
            print(end,g,method,'peak',round(float(w['peak']),6),w['tag'],'slips',sum(float(z['peak'])>=3.14159265 for z in r),'countsWrong',sum(float(z['mincount'])<0 or float(z['maxcount'])>0 for z in r))
