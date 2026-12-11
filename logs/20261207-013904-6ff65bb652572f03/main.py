a=list(map(int,input().split()))
k=int(input())
b=[]
for i in range(len(a)):
  if ((a[i]==k-a[i]) and (a.count(k-a[i])>1)) or ((k-a[i]) in a) :
    c=(a[i],k-a[i])
    if c not in b:
      b.append(c)
print(sorted(b))