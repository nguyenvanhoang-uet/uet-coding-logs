a=list(map(int,input().split()))
d={'positives':0 , 'negatives':0 , 'zeros': 0}
for i in a:
  if i>0:
    d[0]+=1
  elif i<0:
    d[1]+=1
  else:
    d[2]+=1
print(d)