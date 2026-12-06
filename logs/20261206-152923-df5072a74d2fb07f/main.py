def uses_only(word: str, available: str) -> bool:
  for char in word:
    if char not in available:
      return False
  return True
def uses_all(word: str, required: str) -> bool:
  for char in required:
    if char not in word:
      return False
  return True
word = input().lower()
letters = input().lower()
print(uses_only(word, letters))
print(uses_all(word, letters))