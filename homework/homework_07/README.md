# Домашняя работа
---

## Код программы

```python
A1 = [[2, 4, -2], [1, 3, 1], [3, 5, -3]]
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


| Вариант | Решение | Совпадает с NumPy | Перестановок строк |
| --- | --- | --- | --- |
| Без pivoting | `[-1.0, 2.0, 2.0]` | Да | 0 |
| С pivoting | `[-1.0, 2.0, 2.0]` | Да | 1 |

**Вывод:** Перестановка строк включается уже на первом шаге, потому что самый большой по модулю элемент в первом столбце находится в третьей строке (3 > 2 > 1). Программа меняет первую строку на третью. Если бы строки не меняли и делили на a11 = 2, ответ всё равно был бы таким же (-1, 2, 2), так как деление на 2 проходит нормально. Но при делении на меньшее число множители при вычитании строк становятся больше (1,5 вместо 0,67), из-за чего в более сложных системах быстрее накапливается погрешность


---

## Код программы

```python
A_A = [[10, 2, 1], [1, 8, 2], [2, 1, 12]]
b_A = [13, 11, 15]
A_B = [[1, 2, 10], [2, 8, 1], [12, 1, 2]]
b_B = [13, 11, 15]
def check_diag_dominance(A, name="A"):
    n = len(A)
    is_dom = True
    for i in range(n):
        diag = abs(A[i][i])
        off_diag = sum(abs(A[i][j]) for j in range(n) if j != i)
        if diag <= off_diag:
            is_dom = False
    print(f"Диагональное преобладание ({name}): {'Да' if is_dom else 'Нет'}")
for title, M, rhs in [("Система A", A_A, b_A), ("Система B", A_B, b_B)]:
    print(f"\n- {title} -")
    check_diag_dominance(M, title)
    check_matrix_properties(M, title)
    show_steps = title == "Система B"
    x_no_piv, _ = gauss_solve(M, rhs, pivoting=False, verbose=show_steps)
    x_piv, _ = gauss_solve(M, rhs, pivoting=True, verbose=False)
    x_np = np.linalg.solve(np.array(M, dtype=float), np.array(rhs, dtype=float))
    err_no = np.linalg.norm(np.array(x_no_piv) - x_np)
    err_piv = np.linalg.norm(np.array(x_piv) - x_np)
    print(f"Без pivoting: {[round(v, 6) for v in x_no_piv]} | Ошибка: {err_no:.2e}")
    print(f"С pivoting:   {[round(v, 6) for v in x_piv]} | Ошибка: {err_piv:.2e}")
```
## Результаты

![](screen/02.png)


| Система | Диагональное преобладание | det A | cond(A) | Ошибка без pivoting | Ошибка с pivoting |
| --- | --- | --- | --- | --- | --- |
| A | Да | 909.0000 | 1.8991 | 0.00e+00 | 0.00e+00 |
| B | Нет | -909.0000 | 1.8991 | 1.11e-16 | 1.11e-16 |


**Вывод:** Если у матрицы есть диагональное преобладание (система А), то на диагонали стоят самые большие числа, и поэтому метод Гаусса работает устойчиво даже без перестановки строк, ошибка по сравнению с NumPy равна нулю. В системе B такие же уравнения просто перемешаны, поэтому на диагонали оказались маленькие числа. На этой небольшой матрице итоговая погрешность в обоих случаях осталась на уровне машинной точности (1.11e-16), но при счете без перестановок появляются большие промежуточные множители (12 и -5,75). Pivoting помогает системе B: он меняет порядок строк и возвращает крупные числа на диагональ, не давая ошибкам накапливаться на более сложных или больших матрицах. При этом число обусловленности у обеих систем одинаково (1,8991) и от перестановок не меняется, так как обусловленность показывает внутреннее свойство системы уравнений