import isolated as i
i.root=i.Path('../../round1114/transfer/compact')
for n in ['native','matched','axial']:
 for m in range(4):
  print(*i.measure.compare('rest',n,m))
