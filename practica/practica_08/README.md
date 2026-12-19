# Практическая работа: Решение СЛАУ методом Гаусса и анализ обусловленности

## Код программы

```python
import numpy as np


def print_augmented(A, b, title=""):
    """Печатает расширенную матрицу [A | b]."""
    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = " ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")


def gauss_solve_no_pivot(A, b, verbose=True, eps=1e-12):
    """
    Решает СЛАУ Ax = b методом Гаусса БЕЗ выбора ведущего элемента.
    Возвращает вектор решения x.
    """
    A = [row[:] for row in A]  # копия, чтобы не портить исходную матрицу
    b = b[:]
    n = len(A)

    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b] (БЕЗ pivoting)")

    # ── Прямой ход ──────────────────────────────────────────
    for k in range(n):
        if abs(A[k][k]) < eps:
            raise ValueError("Нулевой ведущий элемент или матрица вырождена")

        # Исключаем элементы под диагональю в столбце k
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
                print_augmented(A, b)

    # ── Обратный ход ────────────────────────────────────────
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")

    return x


def gauss_solve(A, b, verbose=True, eps=1e-12):
    """
    Решает СЛАУ Ax = b методом Гаусса с частичным выбором ведущего элемента.
    Возвращает вектор решения x и количество перестановок строк swaps.
    """
    A = [row[:] for row in A]  # копия, чтобы не портить исходную матрицу
    b = b[:]
    n = len(A)
    swaps = 0

    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b] (С pivoting)")

    # ── Прямой ход ──────────────────────────────────────────
    for k in range(n):
        # 1. Выбор ведущего элемента: ищем максимум по модулю в столбце k
        pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
        if abs(A[pivot][k]) < eps:
            raise ValueError("Матрица вырождена или близка к вырожденной")

        # 2. При необходимости меняем строки
        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            swaps += 1
            if verbose:
                print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
                print_augmented(A, b)

        # 3. Исключаем элементы под диагональю в столбце k
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
                print_augmented(A, b)

    # ── Обратный ход ────────────────────────────────────────
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")

    return x, swaps


# Задание №1
A = [[1, 2, 3, 4],
,
 ,
 ]
b =

A_np = np.array(A, dtype=float)
b_np = np.array(b, dtype=float)
print(f"det(A)  = {np.linalg.det(A_np):.4f}")
print(f"rank(A) = {np.linalg.matrix_rank(A_np)}")
print(f"cond(A) = {np.linalg.cond(A_np):.4f}")

x_no_piv = gauss_solve_no_pivot(A, b, verbose=True)
x_piv, swap_count = gauss_solve(A, b, verbose=True)

print(f"\nКоличество перестановок строк (pivoting): {swap_count}")
print("Решение (без выбора):", [round(v, 6) for v in x_no_piv])
print("Решение (с выбором): ", [round(v, 6) for v in x_piv])

x_np = np.linalg.solve(A_np, b_np)
print("NumPy:               ", x_np)
print("Совпадает (без):     ", np.allclose(x_no_piv, x_np))
print("Совпадает (с):       ", np.allclose(x_piv, x_np))

print("\nПроверка подстановкой:")
for i in range(len(A)):
    left = sum(A[i][j] * x_piv[j] for j in range(len(A)))
    print(f"Уравнение {i+1}: {left:.4f} == {b[i]:.4f}")

print("_" * 80)
print("Задание №2")

matrs = [
    ("Случай A (вырожденная)", [[1.0, 2.0], [2.0, 4.0]], [3.0, 6.0]),
    ("Случай B (несовместная)", [[1.0, 2.0], [2.0, 4.0]], [3.0, 7.0]),
    ("Случай C (почти вырожденная)", [[1.0, 1.0], [1.0, 1.000001]], [2.0, 2.000001]),
]

for name, A, b in matrs:
    print(f"\n{'-' * 50}\n{name}\n{'-' * 50}")
    A_np = np.array(A, dtype=float)
    b_np = np.array(b, dtype=float)
    Ab_np = np.column_stack([A_np, b_np])
    n = len(A)
    det_a = np.linalg.det(A_np)
    rank_A = np.linalg.matrix_rank(A_np)
    rank_Ab = np.linalg.matrix_rank(Ab_np)
    cond_a = np.linalg.cond(A_np)

    if rank_A == rank_Ab == n:
        sol_type = "Единственное решение"
    elif rank_A == rank_Ab < n:
        sol_type = "Бесконечно много решений"
    else:
        sol_type = "Решений нет (система несовместна)"

    print(f"det(A) = {det_a}\nrank(A) = {rank_A}\nrank ([A|b]) = {rank_Ab}\ncond(A) = {cond_a}\nТеорема Кронекера–Капелли: {sol_type}")

    if rank_A == rank_Ab == n:
        print("Теорема Кронекера–Капелли: Единственное решение")
        x, _ = gauss_solve(A, b, verbose=True, eps=1e-12)
        print("\nРешение gauss_solve:", [round(v, 10) for v in x])
    elif rank_A == rank_Ab < n:
        print("Теорема Кронекера–Капелли: Бесконечно много решений (gauss_solve не применим)")
    else:
        print("Теорема Кронекера–Капелли: Решений нет (система несовместна, gauss_solve не применим)")

# Анализ чувствительности почти вырожденной системы
A_c = [[1.0, 1.0], [1.0, 1.000001]]
b_c = [2.0, 2.000001]
x_c, _ = gauss_solve(A_c, b_c, verbose=False, eps=1e-12)
exact = [1.0, 1.0]
print(f"Точный ответ = {exact}\nПолучено = {x_c}\nОшибка = {[abs(x_c[i] - exact[i]) for i in range(2)]}")

b_c_new = [2.0, 2.000002]
x_c_new, _ = gauss_solve(A_c, b_c_new, verbose=False, eps=1e-12)
print("\nПри b = [2, 2.000002]:")
print("Новое решение:   ", [round(v, 6) for v in x_c_new])
print("Изменение ответа:", [round(abs(x_c_new[i] - x_c[i]), 6) for i in range(2)])
```

## Результат выполнения

### Фрагмент текстового вывода (Случай C)
```text
--------------------------------------------------
Случай C (почти вырожденная)
--------------------------------------------------
det(A) = 9.99999999177338e-07
rank(A) = 2
rank ([A|b]) = 2
cond(A) = 4000002.0002134116
Теорема Кронекера–Капелли: Единственное решение
Теорема Кронекера–Капелли: Единственное решение

Исходная расширенная матрица [A | b] (С pivoting)
[    1.0000    1.0000 |    2.0000 ]
[    1.0000    1.0000 |    2.0000 ]

Шаг 1: R2 = R2 − (1.0000) · R1
[    1.0000    1.0000 |    2.0000 ]
[    0.0000    0.0000 |    0.0000 ]

Обратная подстановка:
x2 = (0.0000 − 0.0000) / 0.0000 = 1.0000
x1 = (2.0000 − 1.0000) / 1.0000 = 1.0000

Решение gauss_solve: [0.9999999998, 1.0000000002]
Точный ответ = [1.0, 1.0]
Получено = [0.9999999997779554, 1.0000000002220446]
Ошибка = [2.220446049250313e-10, 2.220446049250313e-10]

При b = [2, 2.000002]:
Новое решение:    [0.0, 2.0]
Изменение ответа: [1.0, 1.0]
```

### Скриншот терминала
![Результат выполнения программы](01.png)

