from balance import *
from launch import task
ws=[.391,.3882,.3853364,.38,.375,.37]
start(.25,500,ws,4,'strong')
for w in ws:
    try:task(('strong',w,4,1,.05,200,1600))
    except FileNotFoundError:continue
