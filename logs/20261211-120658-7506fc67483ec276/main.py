s=input().strip()
k=int(input())
d={}
for i in range(s.len(),2):
  if s[i+1]>k:
    d[s[i]]=int(s[i+1])
print(d)
