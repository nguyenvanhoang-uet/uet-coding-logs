name=input().strip()
sinh_nhat=input().strip()
current_year=int(input())
tuoi=sinh_nhat[6::]
if (current_year-int(tuoi)) <0:
  print (f"Calculated age is negative ({current_year-int(tuoi)})!")
else:
  d={"name": name, 'age': current_year-int(tuoi)}
  print(d)