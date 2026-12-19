import sys
sys.path.insert(0,'../../round1030/moving')
import apply
apply.folders[1037]='restore'
for n in [990,1037]:print(n,apply.score(n,'p'))
