from glob import*;p=glob('/input/*')[0];o='';_,*t=open(p).read().split()
while t:
 r,c=map(int,t[:2]);g='#'.join(t[2:r+2]);t=t[r+2:];a={i for i,x in enumerate(g)if x!='#'};f,e,d={g.index('S')},g.index('E'),0
 while f and e not in f:a-=f;f={z+w for z in f for w in(1,-1,-~c,~c)}&a;d+=1
 o+=f'{d*(e in f)or-1}\n'
open('/output/'+p[7:-2]+'out','w').write(o)