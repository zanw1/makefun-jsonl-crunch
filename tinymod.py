def run(d):
 g={}
 for line in d.split(b'\n'):
  if not line:continue
  f=line[1:-1].split(b',');f.sort()
  s=f[1][11:-1];m=int(f[0][5:]);er=f[2][10]==101
  try:l=g[s]
  except KeyError:g[s]=[1,er,m,m]
  else:
   l[0]+=1;l[1]+=er;l[2]+=m
   if m>l[3]:l[3]=m
 F=b'%s,%d,%d,%d,%d'
 return [F%((s,)+tuple(l))for s,l in g.items()],g
