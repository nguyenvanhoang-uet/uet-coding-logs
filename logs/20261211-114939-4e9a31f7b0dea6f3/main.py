a=set(map(int,input().split()))
b=set(map(int,input().split()))
if not a or not b:
  print([])
else:
  chung=list(a&b)
print(sorted(chung))