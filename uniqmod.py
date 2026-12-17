def run(d,name=None):
 rows={};nr=p=0;n=len(d)
 while p<n:
  e=p+32768
  if e<n:
   e=d.rfind(b'\n',p,e)+1
   if e<=p:e=n
  else:e=n
  chunk=d[p:e];p=e
  if chunk[-1]!=10:chunk+=b'\n'
  toks=chunk.replace(b'{',b',').split(b',')
  nr+=(len(toks)-1)//3
  it=iter(toks);next(it)
  for a,b,c in zip(it,it,it):
   if a[2]==101:
    s=a[11:-1]
    if b[2]==116:t=b;m=c[5:-2]
    else:t=c;m=b[5:]
   elif a[2]==116:
    t=a
    if b[2]==101:s=b[11:-1];m=c[5:-2]
    else:s=c[11:-3];m=b[5:]
   else:
    m=a[5:]
    if b[2]==101:s=b[11:-1];t=c
    else:t=b;s=c[11:-3]
   rows[s]=b''.join((s,
    b',1,1,'if t[10]==101 else b',1,0,',m,b',',m))
  del toks,it,chunk
  if len(rows)!=nr:
   return None
 return (list(rows.values()),rows)if len(rows)==nr else None
