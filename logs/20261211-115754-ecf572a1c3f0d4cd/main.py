try :
  a=set(map(int,input().split()))
except EOFError:
  a=[]
try :
  b=set(map(int,input().split()))
except EOFError:
  b=[]
if not a or not b:
  print([])
else:
  chung=list(a&b)
print(sorted(chung))