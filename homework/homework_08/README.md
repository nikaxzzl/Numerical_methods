# Домашняя работа
---

## Код программы

```python
import numpy as np
import matplotlib.pyplot as plt
np.seterr(all="ignore")

def check_diagonal_dominance(A, name="Матрица A"):
    """Проверяет строгое диагональное преобладание для каждой строки."""
    A = np.asarray(A, dtype=float)
    print(f"\n--- Проверка диагонального преобладания ({name}) ---")
    all_strict = True
    for i in range(len(A)):
        diag = abs(A[i, i])
        off_sum = np.sum(np.abs(A[i])) - diag
        is_dom = diag > off_sum
        if not is_dom:
            all_strict = False
        print(
            f"Строка {i + 1}: |a_{i+1}{i+1}| = {diag:.4g}, "
            f"сумма остальных = {off_sum:.4g} -> "
            f"{'ДОМИНИРУЕТ' if is_dom else 'НЕ доминирует'}"
        )
    print(f"Итог: строгое диагональное преобладание {'ВЫПОЛНЕНО' if all_strict else 'НЕ ВЫПОЛНЕНО'}.")
    return all_strict


def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):
    """
    Метод Якоби для решения СЛАУ Ax = b.
    Возвращает: (x, journal, status)
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)

    x = np.zeros(n) if x0 is None else np.array(x0, dtype=float)
    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули — метод Якоби неприменим")

    journal = []
    prev_residual = None

    for k in range(1, max_iter + 1):
        x_new = (b - A @ x + diag * x) / diag
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)

        journal.append({"iter": k, "residual": residual, "step": step})

        if verbose:
            print(f"iter {k:4d}: residual = {residual:.3e}, step = {step:.3e}")

        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"
        prev_residual = residual

        if step < eps or residual < eps:
            return x_new, journal, "ok"

        x = x_new

    return x, journal, "max_iter"


def spectral_radius(A):
    """Вычисляет спектральный радиус матрицы итераций B_J = I - D^(-1)A."""
    D_inv = np.diag(1.0 / np.diag(A))
    B_J = np.eye(len(A)) - D_inv @ A
    return np.max(np.abs(np.linalg.eigvals(B_J)))

print("__--__" * 10)
print("Задача №1")
print("__--__" * 10)
def build_poisson_system(n):
    h = 1.0 / (n + 1)
    A = (2.0 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)) / (h**2)
    b = np.ones(n)
    x_nodes = np.arange(1, n + 1) * h
    u_exact = x_nodes * (1.0 - x_nodes) / 2.0
    return A, b, x_nodes, u_exact


results_t1 = {}
for n in [20, 50]:
    A, b, x_nodes, u_exact = build_poisson_system(n)
    if n == 20:
        check_diagonal_dominance(A, name="Пуассон n=20")
    u_num, journal, status = jacobi(A, b, eps=1e-8, max_iter=50000)
    max_err = np.max(np.abs(u_num - u_exact))
    rho = spectral_radius(A)
    results_t1[n] = (x_nodes, u_exact, u_num, journal, status, max_err, rho)
    print(
        f"n = {n:2d} | Статус: {status} | Итераций: {len(journal):4d} | Макс. ошибка: {max_err:.3e} | rho(B_J) = {rho:.6f}"
    )
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

x20, u_ex20, u_num20, j20, _, _, _ = results_t1[20]
axes[0].plot(x20, u_ex20, "k-", lw=2, label="Точное решение $u(x)$")
axes[0].plot(x20, u_num20, "ro", markersize=5, label="Приближение Якоби ($n=20$)")
axes[0].set_xlabel("$x_i$")
axes[0].set_ylabel("$u(x_i)$")
axes[0].set_title("(а) Решение уравнения Пуассона ($n=20$)")
axes[0].grid(True, alpha=0.3)
axes[0].legend()
for n, color in [(20, "steelblue"), (50, "crimson")]:
    j = results_t1[n][3]
    axes[1].semilogy(
        [r["iter"] for r in j],
        [r["residual"] for r in j],
        color=color,
        lw=2,
        label=f"Невязка ($n={n}$)",
    )
    axes[1].semilogy(
        [r["iter"] for r in j],
        [r["step"] for r in j],
        color=color,
        lw=1.5,
        ls="--",
        alpha=0.7,
        label=f"Шаг ($n={n}$)",
    )
axes[1].set_xlabel("Итерация")
axes[1].set_ylabel("Норма (log-масштаб)")
axes[1].set_title("(б) Сходимость невязки и шага по итерациям")
axes[1].grid(True, alpha=0.3)
axes[1].legend()
plt.tight_layout()
plt.show()
```

---

## Результаты

![](screen/01.png)
![](screen/grafic.png)

| Размер сетки ($n$) | Статус | Число итераций | Максимальная ошибка | Спектральный радиус $\rho(B_J)$ |
| :---: | :---: | :---: | :---: | :---: |
| **20** | `ok` | **1164** | `2.700e-07` | `0.988831` |
| **50** | `ok` | **6177** | `1.041e-06` | `0.998103` |


**Вывод:** Уравнение Пуассона на сетке дает трехдиагональную матрицу с нестрогим диагональным преобладанием. Строгое преобладание есть только в первой и в n строках, а во всех внутренних - равенство. С ростом n от 20 до 50 число итераций увеличивается больше чем в 5 раз (с 1164 до 6177). Это происходит из-за того, что с ростом n матрица становится хуже обусловленной, а спектральный радиус матрицы перехода (B_J) стремится к 1 (растет с 0.988831 до 0.998103), поэтому сходимость замедляется


---

## Код программы

```python

print("__--__" * 10)
print("Задача №2")
print("__--__" * 10)
A2 = np.array([[1, 2, -3, 1], [4, -1, 1, 2], [2, 3, 1, -1], [1, -2, 3, 5],],dtype=float,)
b2 = np.array([5, 0, 10, 3], dtype=float)
check_diagonal_dominance(A2, name="Исходная матрица A")
print(f"Спектральный радиус до перестановки: rho(B_J) = {spectral_radius(A2):.4f}")
x_e1, j_e1, st_e1 = jacobi(A2, b2, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(f"\nЭксперимент 1 (как есть): статус = {st_e1}, итераций = {len(j_e1)}")
perm = [1, 2, 0, 3]
A2_perm = A2[perm]
b2_perm = b2[perm]
check_diagonal_dominance(A2_perm, name="Матрица после перестановки")
print(f"Спектральный радиус после перестановки: rho(B_J) = {spectral_radius(A2_perm):.4f}")
x_e2, j_e2, st_e2 = jacobi(A2_perm, b2_perm, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(f"\nЭксперимент 2 (после перестановки): статус = {st_e2}, итераций = {len(j_e2)}, решение = {np.round(x_e2, 6)}")
rng = np.random.default_rng(0)
x0_variants = {"Нули (zeros)": np.zeros(4), "Единицы (ones)": np.ones(4), "Случайный вектор": rng.normal(size=4),}
print("\nЭксперимент 3 (влияние начального приближения):")
for label, x0_vec in x0_variants.items():
    _, j_e3, st_e3 = jacobi(A2_perm, b2_perm, x0=x0_vec, eps=1e-10, max_iter=500)
    print(f"  x^(0) = {label:18s} -> статус: {st_e3}, итераций: {len(j_e3)}")
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
axes[0].semilogy([r["iter"] for r in j_e1], [r["residual"] for r in j_e1], "r-", lw=2, label="Невязка")
axes[0].semilogy([r["iter"] for r in j_e1], [r["step"] for r in j_e1], "k--", lw=1.5, label="Шаг")
axes[0].set_xlabel("Итерация")
axes[0].set_ylabel("Норма (log-масштаб)")
axes[0].set_title("Эксперимент 1: исходная система (расходимость)")
axes[0].grid(True, alpha=0.3)
axes[0].legend()
axes[1].semilogy([r["iter"] for r in j_e2], [r["residual"] for r in j_e2], "g-", lw=2, label="Невязка")
axes[1].semilogy([r["iter"] for r in j_e2], [r["step"] for r in j_e2], "b--", lw=1.5, label="Шаг")
axes[1].set_xlabel("Итерация")
axes[1].set_ylabel("Норма (log-масштаб)")
axes[1].set_title("Эксперимент 2: после перестановки строк (сходимость)")
axes[1].grid(True, alpha=0.3)
axes[1].legend()
plt.tight_layout()
plt.show()
```
## Результаты

![](screen/02.png)

#### Таблица 1. Проверка диагонального преобладания до и после перестановки строк

| Строка | До перестановки: $|a_{ii}|$ | До перестановки: сумма остальных | Статус (до) | После перестановки: $|a_{ii}|$ | После перестановки: сумма остальных | Статус (после) |
| --- | --- | --- | --- | --- | --- | --- |
| **1** | 1 | 6 | НЕ доминирует | 4 | 4 | НЕ доминирует |
| **2** | 1 | 7 | НЕ доминирует | 3 | 4 | НЕ доминирует |
| **3** | 1 | 6 | НЕ доминирует | 3 | 4 | НЕ доминирует |
| **4** | 5 | 6 | НЕ доминирует | 5 | 6 | НЕ доминирует |

#### Таблица 2. Влияние начального приближения ($x^{(0)} \rightarrow$ итераций)

| Начальное приближение $x^{(0)}$ | Статус | Число итераций |
| --- | --- | --- |
| Нули (`zeros`) | `ok` | **68** |
| Единицы (`ones`) | `ok` | **67** |
| Случайный вектор | `ok` | **68** |

**Вывод:** Исходная система не имеет ни одной строки с диагональным преобладанием, поэтому спектральный радиус матрицы перехода велик B =4.3702>1 и метод Якоби расходится (status = diverged на 239-й итерации). Перестановка строк переносит наибольшие по модулю коэффициенты на главную диагональ и уменьшает спектральный радиус до B = 0.6917<1:  этого хватает для сходимости за 68 итераций, хотя строгое преобладание есть не во всех строках. По теореме о сходимости метода Якоби при B<1 метод сходится при любом начальном векторе $x^{(0)}$  и скорость сходимости — геометрическая прогрессия. Оттого выбор $x^{(0)}$ сказывается на числе итераций лишь логарифмически — разница составляет всего одну итерацию 