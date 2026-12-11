a=list(map(int,input().split()))
k=int(input())
b=[]
for i in range(len(a)):
  if (k-a[i]) in a:
    c=(a[i],k-a[i])
    b.append(c)
print(tuple(sorted(b)))