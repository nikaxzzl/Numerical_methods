### Задача 1 
```python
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
        if f(a) * fc < 0:                  
            b = c
        else:
            a = c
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
```
![](screen/01.png)
**Вывод:** a-b длина отрезка интервала стала меньше на 20 итерации = 10^-6. Это совпадает с теорией: log2 (1/10^−6) = примерно 19.93, при округлении в большую сторону дает 20 делений отрезка пополам

### Задача 2
```python
def f2(x):
    return x**3 - 4 * x
print("Таблица значений на [-3, 3] с шагом 0.5:")
print("x | f(x)")
x = -3.0
while x <= 3.0:
    print(x, "|", f2(x))
    x = round(x + 0.5, 2)
print("\nПроверка целых точек:")
for p in [-3, -2, -1, 0, 1, 2, 3]:
    print("f(", p, ") =", f2(p))
intervals = [[-2.5, -1.5], [-0.5, 0.5], [1.5, 2.5]]
exact_roots = [-2, 0, 2]
print("\nинтервал | корень (числ.) | корень (аналит.) | |Δ| | итераций")
for i in range(3):
    a = intervals[i][0]
    b = intervals[i][1]
    exact = exact_roots[i]

    root, history = bisection(f2, a, b, eps=1e-8)
    delta = abs(root - exact)
    steps = len(history)

    print([a, b], "|", round(root, 8), "|", exact, "|", delta, "|", steps)

root_all, history_all = bisection(f2, -3, 3, eps=1e-8)
print("\nЗапуск на [-3, 3] целиком:")
print("Найденный корень:", root_all, "| Итераций:", len(history_all))
```
![](screen/02.png)
**Вывод:** Число итераций для все корней однакаво, так как интервалы симметричны относительно корней  (-2,0,2) => середина отрезка сразу оказывается точкой с f(c)=0.  При бисекции на всем [−3,3] без локализации метод работает без ошибок, но найдет только средний корень (х = 0 за 1 итерацию), а два других корня потеряет

### Задача 3
```python
def f3(x):
    return math.exp(x) - 3 * x
print("f(0) =", f3(0))
print("f(1) =", round(f3(1), 4))
eps_list = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
iters_list = []
for eps in eps_list:
    root, history = bisection(f3, 0, 1, eps=eps)
    n_fact = len(history)
    iters_list.append(n_fact)
    n_theor = math.ceil(math.log2(1 / eps))
    final_len = history[-1][5]
    print(eps, "|", n_fact, "|", n_theor, "|", final_len, "|", abs(f3(root)))
plt.plot(eps_list, iters_list, marker="o", color="green")
plt.xscale("log")
plt.gca().invert_xaxis()
plt.grid(True)
plt.title("Задача 3: Зависимость числа итераций от точности eps")
plt.xlabel("Точность eps (лог-шкала)")
plt.ylabel("Число итераций")
plt.show()
```
![](screen/03.png)
![](screen/график.png)
**Вывод:** При увеличении точности на два порядка число итераций стабильно растет на 6-7, в табличке шаги идут 7, 14, 20, 27, 34 - это соответствует теории: log2(100) = 6.64 (примерно) это дает линейный рост на графике.  Метод бисекции называют гарантированно сходящимся, потому что если на концах непрерывной функции знаки разные, корень точно не выйдет за пределы интервала. Медленным называют, потому что на каждом шаге отрезок сокращается всего вдвое и метод не использует информацию о производной