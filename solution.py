def fizz_buzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)

def staircase(n, char):
    if n <= 0:
        return ""
    levels = []
    for i in range(1, n + 1):
        s = " " * (n - i)
        c = char * i
        levels.append(s + c)
    return "\n".join(levels)

def cat_and_mouse(x, y, z):
    a_dist = abs(x - z)
    b_dist = abs(y - z)
    if a_dist < b_dist:
        return "Cat A"
    elif b_dist < a_dist:
        return "Cat B"
    else:
        return "Mouse C"