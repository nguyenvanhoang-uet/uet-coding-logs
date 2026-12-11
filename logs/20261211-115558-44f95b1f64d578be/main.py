try :
  a=set(map(int,input().split()))
except:
  a=[]
try :
  b=set(map(int,input().split()))
except:
  b=[]
if not a or not b:
  print([])
else:
  chung=list(a&b)
print(sorted(chung))