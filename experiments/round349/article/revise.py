from pathlib import Path
old=Path('../../round340/article/article.md').read_text().split('## ')
start=old[0].split('**TL')[0]+'''**TL;DR** One algebra generates multiplication and predicts wave interference, but the experiments still require extra assumptions to explain three dimensions, clock rates, bound matter and gravity.

'''
parts=[start]+['## '+old[i] for i in [1,2,3,5,6]]
for i,t in enumerate(parts):
 parts[i]=t.replace('3a.','3.').replace('The previous test used a rectangular path.', 'The arithmetic construction used a rectangular path.').replace('With unbounded integer labels','With unbounded integer labels and signed steps')
Path('article.md').write_text(''.join(parts)+Path('second.md').read_text())
