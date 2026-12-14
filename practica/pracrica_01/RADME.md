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
![Результат выполнения программы](01.png)
