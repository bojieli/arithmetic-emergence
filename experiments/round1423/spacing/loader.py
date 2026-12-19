import hashlib,json
train=False
data=open('/dev/shm/ae1423/tables.json','rb').read()
assert hashlib.sha256(data).hexdigest()=='73a128d428bc6afe144053aa7ac578f611469eda1e40b140528f613c04ec7f1c'
tables=json.loads(data)
