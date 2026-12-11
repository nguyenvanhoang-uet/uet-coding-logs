n=int(input())
D={}
for i in range(n):
  key,v=input().split()
  D[key]=D.setdefault(key,0)+int(v)
k=int(input())
r={}
for i,j in D.items():
  if j>k:
    r[i]=j
R=dict(sorted(r.items()))
if not R:
  print("EMPTY")
else:
  for i,j in R.items():
    print(i,j)
