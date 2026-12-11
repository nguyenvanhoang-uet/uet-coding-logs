s=list(map(int,input().split()))
l=len(s)
flagstart=True
if l<=1:
  print("Vo danh")
else:
  for i in range(1,l):
    if s[i]>s[i-1]:
      flag=True 
      if flag!=flagstart:
        print("Vo danh")
    else:
      flag=False
  if flag==True:
    print("Tang")
  else:
    print("Giam")