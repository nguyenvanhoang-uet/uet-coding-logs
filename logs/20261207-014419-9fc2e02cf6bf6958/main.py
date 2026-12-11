a=list(map(int,input().split()))
k=int(input())
b=[]
for i in range(len(a)):
  if ((k-a[i]) in a):
    if (k-a[i] ==a[i]) and a.count(a[i])>1:
      c=(a[i],k-a[i])
    elif (k-a[i]==a[i]) and a.count(a[i]<=1):
      continue
    else:
      c=(a[i],k-a[i])
      b.append(c)
print(sorted(b))