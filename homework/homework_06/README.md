### Задача 1 
```python
import matplotlib.pyplot as plt


def f(x):
    return x**3 -2*x-5
def df(x):
    return 3*x**2-2
def bisection(f, a,b, eps=1e-10):
    if f(a) * f(b)>0:
        print("На концах трезков значи одинаковые\n")
    for i in range(1,1000):
        c = (a+b)/2.0
        if abs(f(c)) < eps or (b-a)/ 2.0 <eps:
            return c, i
        if f(a)*f(c) < 0:
            b=c
        else:
            a=c


def newton(f, df, x0, eps=1e-10, max_iter=100):
    x = float(x0)
    history=[]

    for i in range (1,max_iter+1):
        fx= f(x)
        dfx=df(x)
        if abs(dfx) < 1e-15:
            return None, i, history
        step = fx/dfx
        x_next = x-step
        history.append((i,x,fx,dfx,abs(step)))
        if abs(step) < eps and abs(f(x_next)) <eps:
            return x_next, i, history
        x=x_next
    return None, max_iter, history
def secan(f, x0, x1, eps=1e-10, max_iter=100):
    x_pred = float(x0)
    x_tek = float(x1)
    history =[]
    for i in range (1,max_iter+1):
        f_pred = f(x_pred)
        f_tek = f(x_tek)
        step = f_tek*(x_tek -x_pred)/(f_tek -f_pred)
        x_next = x_tek - step
        history.append((i, x_tek, f_tek, abs(step)))
        if abs(step)<eps and abs(f(x_next)) < eps:
            return x_next, i, history
        x_pred = x_tek
        x_tek =  x_next
print(f"Локализация: f(2) = {f(2)}, f(3) = {f(3)}\n")
root_bis, iter_bis = bisection(f, 2, 3, 1e-10)
root_new, iter_new, log_new = newton(f, df, 2, 1e-10)
root_sec, iter_sec, log_sec = secan(f, 2, 3, 1e-10)
print("Журнал итераций (Ньютон):")
for it, x, fx, dfx, st in log_new:
    print(f"Итер {it}: x = {x:.12f}, f(x) = {fx:.2e}, шаг = {st:.2e}")

print("\nЖурнал итераций (Секущие):")
for it, x, fx, st in log_sec:
    print(f"Итер {it}: x = {x:.12f}, f(x) = {fx:.2e}, шаг = {st:.2e}")
print("\nИтоговая таблица:")
print(f"{'Метод':<10} | {'Корень':<16} | {'Итераций'}")
print("-" * 38)
print(f"{'Бисекция':<10} | {root_bis:<16.12f} | {iter_bis}\n{'Секущие':<10} | {root_sec:<16.12f} | {iter_sec}\n{'Ньютон':<10} | {root_new:<16.12f} | {iter_new}")
print(f"\nВывод: Ньютон быстрее бисекции в {iter_bis / iter_new:.1f} раз(а)\nРазница корней: {abs(root_new - root_bis):.2e} (< 1e-10, совпадают).")
x_list = []
y_list = []
x = -1.0
while x <= 3.0:
    x_list.append(x)
    y_list.append(f(x))
    x += 0.1
plt.plot(x_list, y_list) 
plt.axhline(0, color="black")
plt.axvline(0, color="black")
plt.grid(True)
plt.show()
```
![](screen/01.png)
![](screen/график_01.png)
**Вывод:** Методу Ньютона хватило 5 шагов, а бисекции 32, следовательно Ньютон быстрее примерно 6.4 При этом все три метода нашли один и тот же корень ч примерно 2.094551481542. Разница между корнями: 2.94e-12


### Задание 2
```python

print("ЗАДАЧА №2")
def f(x):
    return x**3 - 2 * x + 2
def df(x):
    return 3 * x**2 - 2
def bisection(f, a,b, eps=1e-10):
    if f(a) * f(b) > 0:
        print("На концах отрезка знаки одинаковые\n")
    for i in range(1, 1000):
        c=(a+b)/2.0
        if abs(f(c)) < eps or abs(b-a)/2.0 < eps:
            return c, i
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
         
def newton(f, df, x0, eps=1e-10, max_iter=100):
    x = float(x0)
    history = []

    for i in range (1, max_iter+1):
        fx=f(x)
        dfx = df(x)
        if abs(dfx) < 1e-15:
            return None, i, history
        step = fx / dfx
        x_next = x -step
        history.append((i, x,fx,dfx,abs(step)))
        if abs(step) < eps and abs(f(x_next)) < eps:
            return x_next, i, history
        x = x_next
    return None, max_iter, history
def secan(f, x0, x1, eps=1e-10, max_iter=100):
    x_pred = float(x0)
    x_tek = float(x1)
    history = []
    for i in range(1, max_iter+1):
        f_pred = f(x_pred)
        f_tek = f(x_tek)
        if abs(f_tek - f_pred)< 1e-15:
            return None, i, history
        step = f_tek *(x_tek - x_pred)/ (f_tek - f_pred)
        x_next = x_tek -step
        history.append((i, x_tek, f_tek, abs(step)))
        if abs(step) < eps and abs(f(x_next)) < eps:
            return x_next, i, history
        x_pred = x_tek
        x_tek = x_next
    return None, max_iter, history
x_list = [i / 10 for i in range(-30, 31)]
y_list = [f(x) for x in x_list]
plt.plot(x_list, y_list)
plt.axhline(0, color="black")
plt.axvline(0, color="black")
plt.grid(True)
plt.title("График f(x) = x^3 - 2x + 2 на [-3, 3]")
plt.show()
root_new0, iter_new0, log_new0 = newton(f, df, 0, 1e-10, max_iter=10)
print("Журнал итераций (Ньютон, x0 = 0):")
for it, x, fx, dfx, st in log_new0:
    print(f"Итер {it}: x = {x:.6f}, f(x) = {fx:.2e}, f'(x) = {dfx:.2e}, шаг = {st:.2e}")

root_new2, iter_new2, _ = newton(f, df, -2, 1e-10)
root_sec, iter_sec, _ = secan(f, -2, -1, 1e-10)
root_bis, iter_bis = bisection(f, -2, -1, 1e-10)
print("\nИтоговая таблица:")
print(f"{'Метод':<10} | {'Старт':<10} | {'Корень':<18} | {'Итераций'}")
print("-" * 54)
res_new0 = "не сошёлся (цикл)" if root_new0 is None else f"{root_new0:.12f}"
print(f"{'Ньютон':<10} | {'0':<10} | {res_new0:<18} | {iter_new0}")
print(f"{'Ньютон':<10} | {'-2':<10} | {root_new2:<18.12f} | {iter_new2}")
print(f"{'Секущие':<10} | {'-2, -1':<10} | {root_sec:<18.12f} | {iter_sec}")
print(f"{'Бисекция':<10} | {'[-2, -1]':<10} | {root_bis:<18.12f} | {iter_bis}")
```
![](screen/02.png)
![](screen/график_02.png)
**Вывод:** если начать с нуля, то метод НЬЮТОН НЕ НАХОДИТ КОРЕНЬ, а ходито по кругу, потому что касательные в данных точках перекидывают его друг в друга, это происходит из-за производной f`(x)=3x^2−2. Из-за нуля она отрицательная, поэтому касательная уводит в единицу, а в единице она уже положительная и возвращает обратно в ноль. Если начать с х0 = -2, метод находится за 5 шагов

### Задание 3
```python 
def make_funcs(k):
    f = lambda x: math.cos(x) - k * x
    df = lambda x: -math.sin(x) - k
    return f, df

f_05, df_05 = make_funcs(0.5)
print("1. Локализация корня при k = 0.5 на отрезке [0, 2]:")
print(f"   f(0) = {f_05(0):.4f} > 0, f(2) = {f_05(2):.4f} < 0 (знаки разные)\n")

r_bis, it_bis = bisection(f_05, 0.0, 2.0, eps=1e-10)
r_new, it_new, log_new3 = newton(f_05, df_05, 0.0, eps=1e-10)
r_sec, it_sec, log_sec3 = secan(f_05, 0.0, 2.0, eps=1e-10)

print("Журнал итераций (Ньютон, k = 0.5):")
for it, x, fx, dfx, st in log_new3:
    print(f"Итер {it}: x = {x:.12f}, f(x) = {fx:.2e}, шаг = {st:.2e}")

print("\nЖурнал итераций (Секущие, k = 0.5):")
for it, x, fx, st in log_sec3:
    print(f"Итер {it}: x = {x:.12f}, f(x) = {fx:.2e}, шаг = {st:.2e}")

print("\nСравнение трёх методов (k = 0.5, eps = 1e-10):")
print(f"{'Метод':<12} | {'Корень':<15} | {'Итераций':<10}")
print("-" * 42)
print(f"{'Бисекция':<12} | {r_bis:<15.10f} | {it_bis:<10}")
print(f"{'Секущие':<12} | {r_sec:<15.10f} | {it_sec:<10}")
print(f"{'Ньютон':<12} | {r_new:<15.10f} | {it_new:<10}\n")

print("2. Таблица зависимости от параметра k (метод Ньютона, eps = 1e-10):")
print(f"{'k':<6} | {'Корень':<15} | {'Итераций Ньютона':<18}")
print("-" * 45)
for k_val in [0.5, 1, 2, 5]:
    fk, dfk = make_funcs(k_val)
    root_k, iters_k, _ = newton(fk, dfk, 0.0, eps=1e-10)
    print(f"{k_val:<6} | {root_k:<15.10f} | {iters_k:<18}")

print("\n3. Таблица зависимости от точности eps (k = 0.5, метод Ньютона):")
x_exact, _, _ = newton(f_05, df_05, 0.0, eps=1e-15)
print(f"{'eps':<8} | {'Итераций':<10} | {'Фактическая ошибка':<20}")
print("-" * 45)
for eps_val in [1e-4, 1e-8, 1e-12]:
    root_e, iters_e, _ = newton(f_05, df_05, 0.0, eps=eps_val)
    actual_error = abs(root_e - x_exact)
    print(f"{eps_val:<8.0e} | {iters_e:<10} | {actual_error:<20.2e}")

```
![](screen/03.png)

**Вывод:** При увеличении k (от 0.5 до 5) корень приближается к x0=0. Число метода Ньютона с 6 понижается до 4. Ужесточеение ε от 10^-4 до 10^-12 требует еще одну итерации на каждые два знака точности, так как верные знаки удваиваются. Это  подтверждает квадратичную сходимость метода.