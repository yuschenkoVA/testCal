def add (a,b):
    return a+b
def minus (a,b):
    return a-b
def umno (a,b):
    return a*b
def dilenie (a,b):
    if b == 0:
        raise ZeroDivisionError ("Деление на ноль")
    return a/b