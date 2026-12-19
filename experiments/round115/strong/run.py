from study import *
if __name__=='__main__':
    main('bond',[0,1,2,3])
    x=json.loads(Path('results.json').read_text())
    x['larger_tests']={}
    for name,r in x['trials'].items():
        if 'size1600' not in r:continue
        z=r['size1600']
        test=dict(core=abs(z['core'])<.01,amp=abs(z['amp'])<.05,transverse=abs(z['widthR'])<.05,
                  axial=abs(z['widthZ'])<.05,speed=abs(z['relative_velocity'])<.01)
        x['larger_tests'][name]=dict(tests=test,all_pass=all(test.values()))
    print(x['larger_tests'])
    Path('results.json').write_text(json.dumps(x,indent=1,allow_nan=False)+'\n')
