from functools import partial

def f(x:int, y:int) -> int:
    return x + y

# Create a partial function that always adds 5 to its argument
g = partial(f, 5)
print(g(15))

h = partial(g, 10)
print(h())