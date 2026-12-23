import numpy as np
import matplotlib.pyplot as plt

def bilet_8():
    print("~~~Bilet 8~~~")
    A = np.array([[1.0, 2.0], [3.0, 4.0]]) #матрица
    b = np.array([5.0, 6.0]) #вектор правой части
    x = np.linalg.solve(A, b) # линейное уравнение
    det_A = np.linalg.det(A) # определитель
    A_inv = np.linalg.inv(A) # A^-1
    cond_A = np.linalg.cond(A) # числов обусловлености
    residual = np.linalg.norm(A@x-b) # проверка
    print(f"1. Решение и характеристики матрицы:\nРешение x: {x}\ndet(A) = {det_A}\nОбратная матрица A^(-1):\n{A_inv}\nЧисло обусловленности cond(A) = {cond_A}\nНорма невязки ||Ax - b|| = {residual}")
    #2
    b_eps = np.array([5.01, 11.0]) # вектор правой части
    x_eps = np.linalg.solve(A, b_eps) # решаем уравнение с другим вектором правой части
    abs_err = np.linalg.norm(x_eps - x) # абсолютная погрешность расчитываем величену ошибки
    rel_err_x = abs_err / np.linalg.norm(x)  # относительная погрешность | np.linalg.norm(x) - это длина вектора
    rel_err_b = np.linalg.norm(b_eps - b) / np.linalg.norm(b) # обусловленость
    print(f"2. Возмущение правой части b_eps = [5.01, 11]:\nНовое решение x_eps: {x_eps}\nРазница решений (x_eps - x): {x_eps - x}\nОтносительное возмущение входных данных: {rel_err_b:.6f}({rel_err_b * 100}%)\nОтносительная погрешность решения: {rel_err_x} ({rel_err_x * 100}%)")
    #3
    x_plot = np.array([-3.0,-2.0,-1.0,0.0,1.0,2.0,3.0]) # вектор неизвестных
    y_plot = x_plot**2 #
    plt.figure(figsize=(7, 5)) # указываем значение расширение (ш, в)
    plt.plot(x_plot, y_plot, "o-", color="blue", label="y = x²")  # работает с тек. графиком и объектом
    plt.axhline(0, color="gray", lw=0.5) # горизонтальную ось y (y = 0)
    plt.axvline(0, color="gray", lw=0.5) # горизонтальную ось x
    plt.grid(True, alpha=0.3) # сетка для удобства
    plt.xlabel("x") #подписываем х
    plt.ylabel("y") #подписываем у
    plt.title("График функции y = x²")  # название графика
    plt.tight_layout()  # автоматически подгоняет отступы
    plt.show()  # выводим сам график

    # 4
    print("4. Вывод об устойчивости:\nМатрица A невырождена, так как det(A) = {det_A} != 0, и существует обратная матрица A^(-1). Число обусловленности cond(A) = {cond_A} небольшое, следовательно, матрица хорошо обусловлена. При маленьком возмущении правой части (с {b} на {b_eps}, относительное возмущение {rel_err_b}) решение изменилось незначительно: с {x} на {x_eps} (относительная погрешность {rel_err_x})\nИтого: задача хорошо обусловлена, а её решение устойчиво к малым возмущениям входных данных")


bilet_8()