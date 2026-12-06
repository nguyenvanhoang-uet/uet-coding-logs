def uses_only(word: str, available: str) -> bool:
    a=set(word)
    b=set(available)
    for i in range (len(a)):
      for j in range (len(b)):
        if a[i]==a[j]:
          a[i]=1
          break
    s=0
    for k in a:
      if k.isdigit():
        s+=1
    if (s==len(a)):
      return True
    else:
      return False
def uses_all(word: str, required: str) -> bool:
    a=
word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))