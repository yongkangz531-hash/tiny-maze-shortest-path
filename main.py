import os
i=os.listdir('/input')[0];a=iter(open('/input/'+i).read().split());o=open('/output/'+i[:-2]+'out','w')
for _ in[0]*int(next(a)):
 R,C=int(next(a)),int(next(a));t='#'.join(next(a)for _ in[0]*R)
 m=sum(1<<k for k,c in enumerate(t)if'#'!=c);f=v=1<<t.index('S');e=1<<t.index('E');d=0
 while f and f&e<1:f=(f<<1|f>>1|f<<C+1|f>>C+1)&m&~v;v|=f;d+=1
 o.write(f'{d if f else-1}\n')
