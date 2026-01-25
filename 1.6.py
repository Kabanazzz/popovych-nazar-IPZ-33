
def greet(name="Something"):
    return "Sup, " + name
def fact(n):
    if n == 1:
        return 1
    return n * fact(n-1)
print(greet("Who"))
print(fact(6))