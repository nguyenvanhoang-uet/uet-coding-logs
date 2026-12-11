a=list(map(int,input().split()))
k=int(input())
b=[]
for i in range(0,len(a)-k):
  b.append(a[i+k])
print (tuple(b))

  
  