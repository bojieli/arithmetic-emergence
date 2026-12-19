from analyze import read,Path,json
out={}
for rule in ('cubic','edge','affine'):
 data=read(rule,'main')
 rows={}
 for bits,k in enumerate(('raw','32','36','40')):
  errors=[abs(data['intact'][t][j][bits]-data['isolated'][t][j][bits]) for t in range(41) for j in range(8)]
  rows[k]=dict(changed=sum(x!=0 for x in errors),max_abs=max(errors))
 out[rule]=rows
print(out)
Path('overlap.json').write_text(json.dumps(out,indent=1))
