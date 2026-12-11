a=input()
d={}
for item in a.split():
  k,v = item.split(":")
  d.setdefault(k,[]).append(v)
print (d)