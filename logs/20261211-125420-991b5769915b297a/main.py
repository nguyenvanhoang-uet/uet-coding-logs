s=list(map(int,input().split()))
tong=0
for i in range(1,len(s)-1):
  if s[i]>s[i-1] and s[i]>s[i+1]:
    tong+=s[i]
print(tong)