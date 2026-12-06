def swap(a, b) -> (int, int):
    a,b=b,a
    x=(a,b)
    return *x
x, y = map(int, input().split())
x, y = swap(x, y)
print(x, y)