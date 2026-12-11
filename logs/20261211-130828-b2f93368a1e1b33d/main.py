def sum_scores_by_course(records):
    # Add your code here
    return None
n=int(input())
d={}
for i in range(n):
  course,score=input().split()
  d[course]=d.setdefault(course,0)+int(score)
for k,v in d.items():
  print(k,v)