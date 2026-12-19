import runpy
env=runpy.run_path('run.py')
globals().update({k:v for k,v in env.items()if not k.startswith('_')})
def main():
    with tempfile.TemporaryDirectory()as folder:
        td=Path(folder)
        original=(blind.parent/'local/local.cpp').read_text()
        assert original.count('+4*H*pow(sin(2.5*b),2)')==1
        src=original.replace('+4*H*pow(sin(2.5*b),2)','+4*(H+(24*K/25.)*(1-pow(1-pow(cos(2.5*b),8),3)))*pow(sin(2.5*b),2)')
        (td/'local.cpp').write_text(src)
        subprocess.run(['c++','-O3','-std=c++17',td/'local.cpp','-o',td/'local'],check=True)
        for (d,L),cases in groupings().items():
            if L==50:continue
            ans=same_sensor(td,cases,d,L,lattice)
            for v in ans.values():v.pop('pilot',None)
            (path/f'taperedd{d}L{L}.json').write_text(json.dumps(ans,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()
