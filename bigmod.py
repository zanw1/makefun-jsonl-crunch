from _collections import defaultdict
def run(f):
 B=bytes.maketrans;F=b'%s,%d,%d,%d,%d';I=int
 g=defaultdict([0].copy);out=[];ap=out.append
 t=B(b'ms:{}"',b'\t +,\r ');u=B(b'\t +',b'ms:')
 dom=None;da=None;de=[];dea=de.append;dc=0;ds=0;dm=0
 while 1:
  chunk=f.read(65536)
  if not chunk:break
  toks=chunk.translate(t).split(b',')
  if chunk[-1]!=10:
   rt=f.readline().translate(t).split(b',')
   toks[-1]+=rt[0];toks+=rt[1:]
  it=iter(toks);next(it)
  for a,b,c in zip(it,it,it):
   if a==dom:
    if b==b'  tatu  + err ':dea(I(c));continue
    if b==b'  tatu  + ok ':da(I(c));continue
   if a[2]!=101:
    if b[2]==101:a,b=b,a
    else:
     a,c=c,a
     a=a[:-2]if a[-1]==10 else a[:-1]
   if b==b'  tatu  + ok ':
    g[a].append(I(c));continue
   if b[2]!=116:b,c=c,b
   er=b[10]==101;m=I(c)
   if er and a==dom:dea(m);continue
   l=g[a];l.append(m)
   if er:l[0]-=1
  del toks,it,chunk
  if de:
   dc+=len(de);ds+=sum(de)
   if dm!=1000000:
    x=max(de)
    if x>dm:dm=x
   de.clear()
  if dom is None:
   dom=max(g,key=lambda s:len(g[s]));da=g[dom].append
 for s,l in g.items():
  e=-l[0];tt=len(l)-1;sm=sum(l)+e;mx=max(l)
  if s==dom and dc:
   e+=dc;tt+=dc;sm+=ds
   if dm>mx:mx=dm
  ap(F%(s[11:-1].translate(u),tt,e,sm,mx))
 return out,(g,de)
