import matplotlib.pyplot as plt
import math
def f(x):
    return x**3 - 2 * x - 5

def bisection(f, a, b, eps=1e-6, max_iter=100):
    if f(a) * f(b) > 0:
        print("На концах отрезка нет смены знака!")
        return None, []
    history = []
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        length = b - a
        history.append([k, a, b, c, fc, length])

        if length < eps or fc == 0:
            return c, history
        if f(a) * fc < 0:
            b = c
        else:
            a = c

    return (a + b) / 2, history
print("__---__" *10)
print("Задание №1")
print("__---__" *10)
print("f(2) =", f(2))
print("f(3) =", f(3))
root, history = bisection(f, 2, 3, eps=1e-6)
print("\nk | a | b | c | f(c) | b-a")
for row in history:
    k = row[0]
    a = round(row[1], 6)
    b = round(row[2], 6)
    c = round(row[3], 6)
    fc = round(row[4], 6)
    length = round(row[5], 7)
    print(k, "|", a, "|", b, "|", c, "|", fc, "|", length)
print("\nНайденный корень:", round(root, 6))
print("|f(x)| =", abs(f(root)))
print("Меньше 10^-6?", abs(f(root)) < 1e-6)