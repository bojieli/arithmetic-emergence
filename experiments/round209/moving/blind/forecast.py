"""Free, undisplaced reference for the two velocity holdouts."""
from data import *
from refine import common
from tempfile import TemporaryDirectory
import subprocess
def main():
    h=.05
    q=setup(4,60,'rest',0.,0.)
    base=row_data(q,'../local/d4L60restp0g0',True)
    ref=library_at(base,h,0.)
    out={}
    with TemporaryDirectory()as td:
        exe=td+'/local'
        subprocess.run(['c++','-std=c++17','-O3','../local/local.cpp','-o',exe],check=True)
        for n,c in cases().items():
            if c['velocity']not in (.275,-.2):continue
            z=setup(4,60,c['mode'],c['velocity'],0.)
            name=n[:-2]+'0'
            p=Path(name+'.probe')
            if not p.exists():
                B,_=common(4,z['M'])
                arg=' '.join(map(str,sequence(z)))+'\n'+B
                p.write_text(subprocess.check_output([exe],input=arg,text=True))
            d=row_data(z,name,True)
            out[n]=diagnose([d[t]for t in range(294,394)],ref,h)
            print(n,out[n].get('ratio'),out[n].get('accepted'))
    Path('forecast.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()
