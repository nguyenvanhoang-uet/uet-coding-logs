s=input().split()
k=int(input())
d={}
for i in range(len(s),2):
  if int(s[i+1])>k:
    d[s[i]]=int(s[i+1])
print(d)
