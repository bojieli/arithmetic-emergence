from score import *
for law in ('tour','uniform'):
 for job in ('pair200','pair240','raw200'):
  for h in ('.04','.08','.02'):
   try: score(law,job,h,320,36,80)
   except FileNotFoundError:pass
