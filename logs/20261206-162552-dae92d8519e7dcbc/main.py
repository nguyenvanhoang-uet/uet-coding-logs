def uses_only (word:str ,available:str) -> bool:
  for letter in word.lower():
    if letter not in available.lower():
      return False
  return True
def uses_all(word :str ,required:str) -> bool:
  for letter in required.lower():
    if letter not in word.lower():
      return False
  return True
def check_word (word :str , available:str, required: str ) -> bool:
  if len(word) <4:
    return False
  if not uses_all(word , required):
    return False
  if not uses_only(word , available):
    return False
  return True
def word_score (word :str , available: str, required:str) -> int:
   if not (check_word(word , available , required)):
      return 0
    if len(word)==4:
      score=1
    else:
      score=len(word)
    if uses_all(word , available):
      score+=7
    return score
available= input().strip()
required= input().strip()
n=int(input().strip())
total_score=0
for _ in range(n):
  word = input().strip()
  score=word_score(word,available,required)
  total_score+=score
  print (f"{word} {score}")
print (f"Total: {total_score}")