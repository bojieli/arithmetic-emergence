from reduced import *
from glob import glob
import sys,contextlib
for config in [(2.,.2,2100,1210,.394591845,.5,.01),(2.5,.25,2100,1210,.407,.5,.01),(2.5,.25,2100,1210,.394591845,.25,.01),(2.5,.25,2100,1210,.394591845,.5,.005)]:
 panel(*config,200,'peak')
