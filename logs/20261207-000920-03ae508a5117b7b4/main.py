a=list(map(int,input().split()))
b=a[0]*(len(a))
for i in range (1,len(a)):
  b[i]=a[i]+b[i-1]
print(b)