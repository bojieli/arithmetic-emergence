import csv
rows=list(csv.DictReader(open('scores.csv')))
for row in rows:
 print(' '.join(f'{float(row[x]):.6g}' for x in ('h','A','r','abelian','start','age1','age2','first','second','gap','n','bad','amp','ret','drift','centroid','speed','maxoffset','maxgap','miss','meanerr','ret240')))
