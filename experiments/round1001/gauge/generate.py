"""Generate a candidate init.py fork from a R969-family directory."""
from pathlib import Path
import sys
def fork(path):
 src=Path(path).read_text()
 src=src.replace('    def blocks():', '''    from local import shift_cell
    offset=shift_cell(centers[0][1],z,centers[0][0],chi,h,dr,c)
    def blocks():''')
 src=src.replace('                for direction in [-1,1]:','''                # Subtract the body projection before adding the detached plane.
                # The body support has a two-cell guard at 96.
                body=fields
                fields=np.zeros_like(body)
                for direction in [-1,1]:''')
 src=src.replace('                yield fields','''                body[:,:,:,1:-1]+=(delta-.5*offset[5*m:5*m+5,None,None])*(body[:,:,:,2:]-body[:,:,:,:-2])
                yield fields+body''')
 assert 'shift_cell' in src and 'body=fields' in src and 'yield fields+body' in src
 return src
if __name__=='__main__':print(fork(sys.argv[1]))
