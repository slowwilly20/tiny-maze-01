import os
f=os.listdir('/input')[0];a=open('/input/'+f).read().split();i=1;o=''
while i<len(a):
 R,C=map(int,a[i:i+2]);i+=2;g='#'.join(a[i:i+R]);i+=R;e=g.find('E')
 v=s={g.find('S')};d=0
 while s and e not in s:
  s={n for p in s for n in(p-1,p+1,p-C-1,p+C+1)if 0<=n<len(g)and g[n]!='#'}-v
  v|=s;d+=1
 o+=f'{d if s else-1}\n'
os.makedirs('/output',exist_ok=1)
open('/output/'+f[:-3]+'.out','w').write(o)
