a=list(map(int,input().split()))
k=int(input())
b=[]
if k>1 and len(a)==1:
  print(tuple(a))
else:
  for i in range(0,len(a)-k):
    b.append(a[i+k])
  for j in range(0,k):
    b.append(a[j])
  print (tuple(b))

  
  