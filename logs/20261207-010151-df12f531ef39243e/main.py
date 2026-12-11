a=list(map(int,input().split()))
mapa={}
for item in a:
  mapa.setdefault(item ,0)
  mapa[item]+=1
print (mapa)