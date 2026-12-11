s=list(map(int,input().split()))
l=len(s)
streak1=1
streak2=1
flag=True
if l<=1:
  print("Vo danh")
else:
  for i in range(1,l):
    if s[i]>s[i-1]:
      streak1+=1
    elif s[i]<s[i-1]:
      streak2+=1
    else:
      print("Vo danh")
      flag=False
      break
if flag:
  if streak1==l:
    print("Tang")
  elif streak2==l:
    print("Giam")
  else:
    print("Vo danh")