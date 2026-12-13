from bisect import*
import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0]
d=[*map(int,open(i+'/'+f).read().split())];r=''
for _ in range(d.pop(0)):
 t=[]
 for x in d[1:1+d[0]]:j=bisect_left(t,x);t[j:j+1]=[x]
 r+=f'{len(t)}\n';d=d[1+d[0]:]
open(o+'/'+f[:-2]+'out','w').write(r)
