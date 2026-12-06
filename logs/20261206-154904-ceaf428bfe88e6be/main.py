def is_isomorphic(a: str, b: str) -> bool:
  x="abcdefghijklmnopqrstuvwxyz"
  y="zyxwvutsrqponmlkjihgfedcba"
  for i in range(len(a)):
    idx1=x.find(a[i])
    idx2=y.find(b[i])
    if (a[i]!=b[i]):
      if (idx1!=idx2):
        return False
  return True
      
a, b = input().split()
print(is_isomorphic(a, b))