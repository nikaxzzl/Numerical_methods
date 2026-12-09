# Отчёт по лабораторной работе: Сравнение производительности циклов Python и векторизации в NumPy

## Цель работы
Сравнить скорость выполнения и точность вычислений базовых матричных операций (суммирование по строкам, поиск максимумов и их индексов по столбцам) при реализации на чистых циклах Python и с помощью векторизованных методов библиотеки NumPy.

---

## Код программы

```python
A1 = [
    [2, 4, -2],
    [1, 3, 1],
    [3, 5, -3],
]
b1 = [2, 7, 1]

check_matrix_properties(A1, "A1")
x1_no_piv, swaps1_no = gauss_solve(A1, b1, pivoting=False, verbose=True)
x1_piv, swaps1_piv = gauss_solve(A1, b1, pivoting=True, verbose=True)
x1_np = np.linalg.solve(np.array(A1, dtype=float), np.array(b1, dtype=float))
print(f"Без pivoting: {[round(v, 6) for v in x1_no_piv]}, перестановок: {swaps1_no}, совпадает с NumPy: {np.allclose(x1_no_piv, x1_np)}")
print(f"С pivoting: {[round(v, 6) for v in x1_piv]}, перестановок: {swaps1_piv}, совпадает с NumPy: {np.allclose(x1_piv, x1_np)}")
print(f"NumPy solve: {x1_np}")
residual1 = np.dot(A1, x1_piv) - np.array(b1)
print(f"Невязка Ax - b: {residual1}")
```

---

## Результаты

![](screen/01.png)


**Вывод:** Когда увеличении k от 0.5 до 5 корень приближается к x0=0. Число метода Ньютона с 6 понижается до 4. Ужесточеение ε от 10^-4 до 10^-12 требует еще одну итерации на каждые два знака точности, так как верные знаки удваиваются. Это  подтверждает квадратичную сходимость метода