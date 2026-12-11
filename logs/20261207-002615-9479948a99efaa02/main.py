a=list(map(int,input().split()))
k=int(input())
b=[]
for i in range(0,len(a)-k):
  b.append(a[i+k])
for j in range(0,k):
  b.append(a[j])
print (tuple(b))

  
  