import sys
sys.path.insert(0,'../../round868/interaction')
from matched import score
for tag in ['mixed','pure']:
 try:score(tag,'.48')
 except FileNotFoundError as e:print('pending',e)
