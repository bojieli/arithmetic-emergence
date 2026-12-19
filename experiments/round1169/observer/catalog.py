# path to source data, remote host, velocity, channel, spacing
H=2/3;J=10/13
jobs={}
def register(r,folder,host,h,k,**tags):
 for tag,v in tags.items():jobs[str(r)+'-'+tag]=(folder,'cloudml'+host,h,k,v)
register(1161,'1161/pair','2',H,5,rest=0,axial=.3)
register(1161,'1161/wide','3',H,5,wide=.5)
register(1168,'1168/light','3',H,0,rest=0,wide=.5)
register('1168b','1168/three','3',H,0,axial=.3)
register(1150,'1150/wide','2',.5,5,rest=0,wide=.5)
register(1152,'1152/axial','2',.5,5,axial=.3)
register(1155,'1155/joint','3',.5,0,rest=0,axial=.3)
register(1156,'1156/refine','',.5,0,k1=.5)
register(1165,'1165/wide','',J,5,rest=0,wide=.5)
register(1170,'1170/light','3',J,0,axial=.5)
register(1170,'1170/rest','',J,0,rest=0)
register(1171,'1171/holdout','2',.5,5,half=.4)
register(1171,'1171/holdout','2',H,5,medium=.4)
register('1172f','1172/fine','',.5,0,axial=.4)
register(1172,'1172/light','3',H,0,axial=.4)
cases={
 'midfast':(.5,H,['1168-rest','1161-rest'],['1168-wide','1161-wide']),
 'midslow':(.3,H,['1168-rest','1161-rest'],['1168b-axial','1161-axial']),
 'finefast':(.5,.5,['1155-rest','1150-rest'],['1156-k1','1150-wide']),
 'fineslow':(.3,.5,['1155-rest','1150-rest'],['1155-axial','1152-axial']),
 'extra':(.5,J,['1170-rest','1165-rest'],['1170-axial','1165-wide']),
 'newhalf':(.4,.5,['1141-rest','1147-rest'],['1172f-axial','1171-half']),
 'newmid':(.4,H,['1159-rest','1148-rest'],['1172-axial','1171-medium'])}
register(1174,'1174/light','2',H,0,axial=1/5**.5)
register(1174,'1174/heavy','',H,5,heavy=1/5**.5)
for r,host in ((1182,''),(1185,''),(1187,'2')):
 register(r,str(r)+'/light','2',H,0,axial=1/5**.5)
 register(r,str(r)+'/heavy',host,H,5,heavy=1/5**.5)
for r in (1194,1195):
 register(r,str(r)+'/light','2',H,0,axial=1/5**.5)
 register(r,str(r)+'/heavy','',H,5,heavy=1/5**.5)
