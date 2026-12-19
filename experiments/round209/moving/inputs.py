"""Generate two input files for a single CUDA replay, without network access."""
from settings import *
from ball import basis
from argparse import ArgumentParser

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('case')
    p.add_argument('folder',type=Path)
    p.add_argument('--aperture',action='store_true')
    args=p.parse_args()
    runs={n:c for j in range(4)for n,c in jobs(j).items()}
    if args.aperture:
        runs.update({f'd4L60{mode}p{round(v*1000)}g{round(g*1000)}':setup(4,60,mode,v,g)
                     for g in (0.,.032)for v in (0.,.20,.35)for mode in (('boost','shift')if v else ('rest',))})
    if args.case not in runs:p.error('choose one of '+' '.join(runs))
    c=runs[args.case]
    folder=args.folder
    folder.mkdir(exist_ok=False)
    (folder/'cell.txt').write_text(basis(c))
    (folder/'launch.txt').write_text(' '.join(map(str,sequence(c)))+'\n')
    (folder/(args.case+'.json')).write_text(json.dumps(c,indent=1)+'\n')
    root=Path('local')if args.aperture else Path('.')
    (folder/'clock.cu').write_bytes((root/'clock.cu').read_bytes())
    print('Case',args.case,'folder',folder,'mesh',c['m'],'memory test MiB',round(c['m']**3*74/2**20)+1500)
if __name__=='__main__':main()
