a=input()
d={k: v.split(",") for k,v in (item.split(":") for item in a.split())}
print(d)