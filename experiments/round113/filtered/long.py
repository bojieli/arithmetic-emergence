from gpu import *
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    for phase in map(int,sys.argv[1:]):
        for name,c in jobs(phase).items():
            if not c['gamma']:continue
            if not Path(name+'.txt').exists():launch({name:c})
