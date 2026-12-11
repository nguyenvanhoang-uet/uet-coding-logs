a=input().split(" ")
d={}
for i in range(len(a)):
  if i%2==1:
    d[a[i]]=0
i=0
for j in range(len(a)):
  i+=1
  if j%2==0:
    d[a[i]]=a[j]
print (d)