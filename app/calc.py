"""Small module used as a coverage target for the wave30 ruleset tests."""


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    if b == 0:
        raise ZeroDivisionError("b must not be zero")
    return a / b


def clamp(x, lo, hi):
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x


def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def parity(n):
    if n % 2 == 0:
        return "even"
    return "odd"


def fizzbuzz(n):
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def lerp(a, b, t):
    if t < 0:
        t = 0
    if t > 1:
        t = 1
    return a + (b - a) * t


def broken_call():
    # wrong number of arguments (lerp takes 3)
    return lerp(1, 2)


def broken_noncallable():
    value = 3
    return value()


def broken_format(a):
    return "{0} {1} {2}".format(a)

# T4b fresh-analysis commit 2026-12-24T07:14:06Z


def broken_clamp_call():
    # clamp() takes 3 arguments
    return clamp(1)


def broken_format_four(a, b):
    return "{0} {1} {2} {3}".format(a, b)
