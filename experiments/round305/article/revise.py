import re
from pathlib import Path
s=Path('../../round297/article/article.md').read_text()
def f(j):return j+2*(j>=9)+(j>=11)+(j>=26)
s=re.sub(r'^## (\d+)\.',lambda x:'## '+str(f(int(x[1])))+'.',s,flags=re.M)
s=re.sub(r'section (\d+)',lambda x:'section '+str(f(int(x[1]))),s)
for j,src in [(11,'local'),(14,'dim'),(30,'gravity')]:
 k='## '+str(j)+'.'
 s=s.replace(k,Path(src+'.md').read_text()+k)
s=re.sub(r'^\*\*TL;DR\*\* .*','**TL;DR** The arithmetic of a simulated space predicts where a wave cancels, but the same arithmetic permits different travel times and has yet to explain three dimensions or gravity.',s,flags=re.M)
s=s.replace('Which arithmetic can the observer reconstruct?', 'What remains unknowable even with every sensor?')
s=s.replace('We hid every coordinate','In a separate test we hid every coordinate')
a=s.index('**What have we demonstrated?**')
b=s.index('**What comes from the observer?**')
s=s[:a]+'''**What follows from the algebra?** Addition counts repeated transformations. Multiplication counts how many times a rectangular loop performs the same local operation. When the paths have equal weight, the measured cycle can predict exactly where the first wave signal cancels. Changing the available paths changed the arrival time without changing the arithmetic.\n\n'''+s[b:]
s=s.replace('The results do not select three spatial dimensions.', 'The three-dimensional result required an external source that the tested dynamics failed to produce.')
Path('article.md').write_text(s)
