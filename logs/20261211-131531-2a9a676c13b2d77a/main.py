n=int(input())
D={}
for i in range(n):
  key,v=input().split()
  D[key]=D.setdefault(key,0)+int(v)
k=int(input())
R={}
for i,j in D.items():
  if j>k:
    R[i]=j
if not R:
  print("EMPTY")
else:
  for i,j in R.items():
    print(i,j)
