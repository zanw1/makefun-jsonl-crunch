from os import environ,listdir,_exit
from os.path import getsize
from gc import disable
disable()
DIR=__file__[:-7]or'.'
def cold(n):
 g={};exec(open(DIR+'/'+n+'.py','rb').read(),g);return g['run']
def main():
 i=environ.get('MAKEFUN_INPUT_DIR','/input');o=environ.get('MAKEFUN_OUTPUT_DIR','/output')
 nm=listdir(i)[0];path=i+'/'+nm;r=None
 if getsize(path)>2097152:
  with open(path,'rb')as f:r=cold('bigmod')(f)
 else:
  d=open(path,'rb').read()
  if len(d)<16384:r=cold('tinymod')(d)
  else:
   h=d[:8192];cut=h.rfind(b'\n')
   sv=[p[:p.find(b'"')]for p in h[:cut].split(b'"service":"')[1:]]if cut>0 else[]
   u=len(set(sv))
   if len(sv)>15 and u==1:r=cold('onemod')(d,sv[0])
   elif len(sv)>15 and u==len(sv):r=cold('uniqmod')(d)
   else:
    s=h[:cut+1];nl=s.count(b'\n')
    if s.count(b'{"service":"')==nl==s.count(b'","status":"'):r=cold('canonmod')(d)
   if r is None:r=cold('genmod')(d)
 out,keep=r;out.sort();out.append(b'')
 with open(o+'/'+nm[:-3]+'.out','wb')as f:f.write(b'\n'.join(out))
 _exit(0)
main()
