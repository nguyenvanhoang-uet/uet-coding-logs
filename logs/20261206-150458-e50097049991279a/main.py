def is_perfect_number(x:int) -> bool:
    if x==1:
      return False
    else:
      s=1
      for i in range(2,x//2+1):
        if x%i==0:
          s+=i
      if s==x:
        return True
      else:
        return False
x = int(input())
print(is_perfect_number(x))