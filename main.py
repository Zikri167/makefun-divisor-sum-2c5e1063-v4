import os,glob,math as m
p=lambda n:all(a==n or(x:=pow(a,n-1>>(s:=(n-1&1-n).bit_length()-1),n))in(1,n-1)or any((x:=x*x%n)==n-1 for _ in[0]*~-s)for a in(2,3,5,7,11,13,17,19,23,29,31,37))
def r(n,c=1):
 y=x=2;l=k=1;g=1
 while g<2:
  if k<1:x=y;l*=2;k=l
  t=y;q=1
  for _ in[0]*128:y=(y*y+c)%n;q=q*(x-y)%n
  g=m.gcd(q,n);k-=128
 if g==n:g=1
 while g<2:t=(t*t+c)%n;g=m.gcd(x-t,n)
 return g<n and g or r(n,c+1)
f=lambda n:p(n)and[n]or f(d:=r(n))+f(n//d)
def g(n):l=f(n);return m.prod((q**-~l.count(q)-1)//~-q for q in set(l))
h=lambda d,o=None:[print(g(int(v)),file=o)for v in d.read().split()[1:]]
a=glob.glob('/input/*.in')
for t in a:os.makedirs('/output',511,1);h(open(t),open('/output/'+t[7:-3]+'.out','w'))
a or h(open(0))
