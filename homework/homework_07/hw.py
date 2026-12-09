import numpy as np
def print_augmented(A, b, title=""):
    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = " ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")
def gauss_solve(A, b, pivoting=True, verbose=True, eps=1e-12):
    A = [list(map(float, row)) for row in A]
    b = list(map(float, b))
    n = len(A)
    swaps = 0

    if verbose:
        mode = "с pivoting" if pivoting else "без pivoting"
        print_augmented(A, b, f"Исходная расширенная матрица [A | b] ({mode})")
    for k in range(n):
            if pivoting:
                pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
                if abs(A[pivot][k]) < eps:
                    raise ValueError("Матрица вырождена или близка к вырожденной")
                if pivot != k:
                    A[k], A[pivot] = A[pivot], A[k]
                    b[k], b[pivot] = b[pivot], b[k]
                    swaps += 1
                    if verbose:
                        print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
                        print_augmented(A, b)
            else:
                if abs(A[k][k]) < eps:
                    raise ValueError(f"Нулевой ведущий элемент на шаге {k+1}")

            for i in range(k + 1, n):
                factor = A[i][k] / A[k][k]
                if abs(factor) < eps:
                    continue
                for j in range(k, n):
                    A[i][j] -= factor * A[k][j]
                b[i] -= factor * b[k]
                if verbose:
                    print(f"\nШаг {k+1}: R{i+1} = R{i+1} - ({factor:.4f}) * R{k+1}")
                    print_augmented(A, b)
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} - {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")

    return x, swaps
def check_matrix_properties(A, name="A"):
    A_np = np.array(A, dtype=float)
    det = np.linalg.det(A_np)
    rank = np.linalg.matrix_rank(A_np)
    cond = np.linalg.cond(A_np)
    print(f"Матрица {name}: det = {det:.4f}, rank = {rank}, cond = {cond:.4f}")
    return det, rank, cond

print("__--__" * 10)
print("Задача №1")
print("__--__" * 10)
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


print("__--__" * 10)
print("Задача №2")
print("__--__" * 10)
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