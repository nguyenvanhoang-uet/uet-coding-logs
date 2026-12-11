a=list(map(int,input().split()))
k=int(input())
b=[]
print("(" ,end="")
for i in range(0,len(a)-k):
  b.append(a[i+k])
print (tuple(b))

  
  