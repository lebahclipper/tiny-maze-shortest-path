import glob
f=glob.glob('/input/*')[0];t=open(f).read().split();del t[0];o=''
while t:
 R=int(t[0]);g=t[2:R+2];del t[:R+2];W=len(g[0])+2;s='##'.join(['#'*W,*g,'#'*W]);v={s.find('S'):0};q=[*v]
 for x in q:
  for y in x-1,x+1,x-W,x+W:
   if(s[y]>'#')>(y in v):v[y]=v[x]+1;q+=y,
 o+=f'{v.get(s.find("E"),-1)}\n'
open('/output/'+f[7:-3]+'.out','w').write(o)