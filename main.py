import os
i=os.environ.get('MAKEFUN_INPUT_DIR','/input')
o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(i)[0]
t=open(i+'/'+n).read().split()[1:];a=''
while t:
 r=int(t.pop(0));w=int(t.pop(0))+1;g=[t.pop(0)for _ in range(r)];s='#'*w+'#'.join(g)+'#'*w
 q=[s.index('S')];d={q[0]:0}
 for x in q:
  for j in x-w,x+w,x-1,x+1:
   if j not in d and s[j]!='#':d[j]=d[x]+1;q+=[j]
 a+=str(d.get(s.index('E'),-1))+'\n'
open(o+'/'+n[:-2]+'out','w').write(a)