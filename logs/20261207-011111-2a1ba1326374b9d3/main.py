a=list(map(int,input().split()))
mapa={}
for item in a:
  mapa.setdefault(item ,0)
  mapa[item]+=1
ap=0
minnum=float('inf')
for key,val in mapa.items():
  if val>ap:
    ap=val
    minnum=key
  if val==ap:
    minnum=min(minnum,key)
print(minnum)