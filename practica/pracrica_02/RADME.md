# Практическая работа №1: Погрешности вычислений

## Код программы

```python
import math 

def relative_error(approx, exact):
    return abs((approx - exact) / exact)

def main():
    # 1
    print(f"(π)и (3.14):\n{relative_error(3.14, math.pi)}")
    # 2
    print(f"((0.1+0.2))и (0.3): {relative_error((0.1 + 0.2), 0.3)}")
    # 3
    num = [0.1] * 1_000_000
    naive = sum(num)
    fsum  = math.fsum(num)
    exact = 100_000.0  

    print(f"Относительная ошибка naive: {relative_error(naive, exact)}")
    print(f"Относительная ошибка fsum: {relative_error(fsum, exact)}")
    
    print(f"милион sym:{naive}")
    print(f"милион fsum:{fsum}")

if __name__ == "__main__":
    main()
```

## Результат выполнения

### Текстовый вывод
```text
(π)и (3.14):
0.0005069573828972128
((0.1+0.2))и (0.3): 1.8503717077085943e-16
Относительная ошибка naive: 1.3328826753422619e-11
Относительная ошибка fsum: 0.0
милион sym:100000.00000133288
милион fsum:100000.0
```

### Скриншот терминала
![Результат выполнения программы 1](01.png)

---

# Практическая работа №2: Потеря значимости при вычитании близких чисел

## Код программы

```python
import math

def experiment(f_bad, f_good, xs, f_exact):
    print(f"{'x':>10} | {'bad':>14} | {'good':>14} | "
          f"{'err_bad':>10} | {'err_good':>10}")
    print("-" * 78)
    for x in xs:
        b  = f_bad(x)
        g  = f_good(x)
        ex = f_exact(x)                    
        eb = abs(b - ex) / abs(ex) if ex else float('inf')
        eg = abs(g - ex) / abs(ex) if ex else float('inf')
        print(f"{x:>10.0e} | {b:>14.8e} | {g:>14.8e} | "
              f"{eb:>10.2e} | {eg:>10.2e}")

xs = [1e-4, 1e-2, 1.0, 1e2, 1e10, 1e12, 1e14]
experiment(
    f_bad  = lambda x: math.sqrt(x + 1) - math.sqrt(x),
    f_good = lambda x: 1.0 / (math.sqrt(x + 1) + math.sqrt(x)),
    xs     = xs,
    f_exact= lambda x: 1.0 / (math.sqrt(x + 1) + math.sqrt(x))
)
```

## Результат выполнения

### Текстовый вывод
```text
         x |            bad |           good |    err_bad |   err_good
------------------------------------------------------------------------------
     1e-04 | 9.90049999e-01 | 9.90049999e-01 |   2.24e-16 |   0.00e+00
     1e-02 | 9.04987562e-01 | 9.04987562e-01 |   0.00e+00 |   0.00e+00
     1e+00 | 4.14213562e-01 | 4.14213562e-01 |   1.34e-16 |   0.00e+00
     1e+02 | 4.98756211e-02 | 4.98756211e-02 |   6.54e-15 |   0.00e+00
     1e+10 | 4.99999442e-06 | 5.00000000e-06 |   1.12e-06 |   0.00e+00
     1e+12 | 5.00003807e-07 | 5.00000000e-07 |   7.61e-06 |   0.00e+00
     1e+14 | 5.02914190e-08 | 5.00000000e-08 |   5.83e-03 |   0.00e+00
```

### Скриншот терминала
![Результат выполнения программы 2](02.png)
