n=int(input())
D={}
for i in range(n):
  key,v=input().split()
  D[key]=D.setdefault(key,0)+int(v)
k=int(input())
R={}
for key,v in D.items():
  if v>k:
    R[k]=v
if not R:
  print("EMPTY")
else:
  for item in R:
    print(item)
