a=list(map(int,input().split()))
k=int(input())
b=[]
for i in range(len(a)):
  if ((k-a[i]) in a) and ((a[i]==k-a[i]) and (a.count(k-a[i])>1)):
    c=(a[i],k-a[i])
    if c not in b:
      b.append(c)
print(sorted(b))