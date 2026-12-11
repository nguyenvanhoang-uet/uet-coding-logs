a=eval(input())
b=eval(input())
for k,v in b.items():
  if k in a:
    a[k]+=v
  else:
    a[k]=v
print(dict(sorted(a.items())))