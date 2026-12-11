s=list(map(int,input().split()))
l=len(s)
chenhlech=1
if l<=1:
  print("Vo danh")
else:
  for i in range(1,l):
    if s[i]>=s[i-1]:
      chenhlech+=1
    else:
      chenhlech-=1
if chenhlech==1:
  print("Vo danh")
elif chenhlech<1:
  if (chenhlech*-1)+2==l:
    print("Giam")
  else:
    print("Vo danh")
else:
  if chenhlech==l:
    print("Tang")
  else:
    print("Vo danh")