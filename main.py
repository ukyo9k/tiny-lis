import os
from bisect import*
f=os.listdir('/input')[0]
g=map(int,open('/input/'+f).read().split())
o=[]
for _ in range(next(g)):
 s=[]
 for x in range(next(g)):
  v=next(g);j=bisect_left(s,v);s[j:j+1]=[v]
 o+=str(len(s)),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o+['']))
