# Домашняя работа
---
## Задание №1
## Код программы
```python
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(3)
n1, n2 = 10, 15
n = n1 + n2

x = rng.uniform(0, 10, n)
y_true = 4.0 * x - 1.0

noise1 = rng.normal(0, 0.5, n1)
noise2 = rng.normal(0, 3.0, n2)
noise = np.concatenate([noise1, noise2])
y = y_true + noise

sum_x = np.sum(x)
sum_y = np.sum(y)
sum_xx = np.sum(x * x)
sum_xy = np.sum(x * y)

a_ols = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x**2)
b_ols = (sum_y - a_ols * sum_x) / n
y_pred_ols = a_ols * x + b_ols

sigma = np.concatenate([np.full(n1, 0.5), np.full(n2, 3.0)])
w = 1.0 / (sigma**2)

sum_w = np.sum(w)
sum_wx = np.sum(w * x)
sum_wy = np.sum(w * y)
sum_wxx = np.sum(w * x * x)
sum_wxy = np.sum(w * x * y)

a_wls = (sum_w * sum_wxy - sum_wx * sum_wy) / (sum_w * sum_wxx - sum_wx**2)
b_wls = (sum_wy - a_wls * sum_wx) / sum_w
y_pred_wls = a_wls * x + b_wls


def calc_metrics(y_obs, y_hat):
  ss_res = np.sum((y_obs - y_hat) ** 2)
  ss_tot = np.sum((y_obs - np.mean(y_obs)) ** 2)
  r2 = 1 - ss_res / ss_tot
  rmse = np.sqrt(ss_res / len(y_obs))
  return r2, rmse


r2_ols, rmse_ols = calc_metrics(y, y_pred_ols)
r2_wls, rmse_wls = calc_metrics(y, y_pred_wls)

print(
    f"Обычный МНК:    a = {a_ols:.4f}, b = {b_ols:.4f}, R2 = {r2_ols:.4f},"
    f" RMSE = {rmse_ols:.4f}"
)
print(
    f"Взвешенный МНК: a = {a_wls:.4f}, b = {b_wls:.4f}, R2 = {r2_wls:.4f},"
    f" RMSE = {rmse_wls:.4f}"
)


fig, axes = plt.subplots(1, 2, figsize=(14, 5))


x_line = np.linspace(0, 10, 100)
axes[0].scatter(
    x[:n1],
    y[:n1],
    color="blue",
    marker="o",
    label=r"Точные ($\sigma_1 = 0.5$)",
)
axes[0].scatter(
    x[n1:],
    y[n1:],
    color="orange",
    marker="^",
    label=r"Шумные ($\sigma_2 = 3.0$)",
)
axes[0].plot(
    x_line, 4.0 * x_line - 1.0, "g--", lw=2, label="Истина: y = 4.0x - 1.0"
)
axes[0].plot(
    x_line,
    a_ols * x_line + b_ols,
    "r-",
    lw=1.5,
    label=f"Обычный МНК: y = {a_ols:.2f}x + {b_ols:.2f}",
)
axes[0].plot(
    x_line,
    a_wls * x_line + b_wls,
    "b-",
    lw=2,
    label=f"Взвешенный МНК: y = {a_wls:.2f}x + {b_wls:.2f}",
)
axes[0].set_xlabel("x")
axes[0].set_ylabel("y")
axes[0].set_title("Сравнение обычного и взвешенного МНК")
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# График 2: Остатки
res_ols = y - y_pred_ols
res_wls = y - y_pred_wls
axes[1].scatter(
    y_pred_ols, res_ols, color="red", alpha=0.7, label="Остатки (Обычный МНК)"
)
axes[1].scatter(
    y_pred_wls,
    res_wls,
    color="blue",
    marker="x",
    alpha=0.8,
    label="Остатки (Взвешенный МНК)",
)
axes[1].axhline(0, color="black", linestyle="--", lw=1)
axes[1].set_xlabel(r"Прогноз $\hat{y}$")
axes[1].set_ylabel(r"Остаток $y - \hat{y}$")
axes[1].set_title("График остатков")
axes[1].legend()
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("1.png", dpi=150)
plt.show()
```

## Результаты

![](1.png)

| Метод | $a$ | $b$ | $R^2$ | $	ext{RMSE}$ |
| :--- | :---: | :---: | :---: | :---: |
| Обычный МНК | $3.9572$ | $-0.8376$ | $0.9466$ | $2.6213$ |
| Взвешенный МНК | $3.9296$ | $-0.5803$ | $0.9465$ | $2.6255$ |
| Истина | $4.0$ | $-1.0$ | — | — |

```text
Обычный МНК:    a = 3.9572, b = -0.8376, R2 = 0.9466, RMSE = 2.6213
Взвешенный МНК: a = 3.9296, b = -0.5803, R2 = 0.9465, RMSE = 2.6255
```

**Анализ графиков (пункты 5–6):**
* На первом графике синие точки (точные измерения, $\sigma_1 = 0.5$) лежат практически на истинной прямой, тогда как оранжевые треугольники (шумные измерения, $\sigma_2 = 3.0$) имеют заметный вертикальный разброс.
* На графике остатков видно, что **разброс остатков значительно больше у второй группы точек** (вылеты до $-8.6$ и $+4.5$), тогда как у первых 10 точных наблюдений остатки лежат очень близко к нулевой линии.

**Вывод:** В этом эксперименте обычный МНК ($a = 3.9572$, $b = -0.8376$) попал чуть ближе к правильным значениям ($a = 4.0$, $b = -1.0$), чем взвешенный МНК ($a = 3.9296$, $b = -0.5803$). Так вышло чисто случайно, потому что выборка маленькая — всего 10 точных точек. Но вообще, если точность измерений разная, взвешенный МНК работает разумнее: он даёт большой вес ($w_i = 1/\sigma_i^2$) точным точкам и гасит влияние сильно зашумлённых ($\sigma_2 = 3.0$), чтобы они не перетягивали прямую на себя. Обычный МНК смотрит на все точки одинаково, из-за чего выбросы сильно портят итоговую картину. Главная идея взвешенного МНК — **гетероскедастичность**, то есть разброс шума у разных точек не постоянный, и мы заранее знаем, насколько сильно шумит каждая точка (или хотя бы как эти шумы соотносятся).

---
## Задание №2
## Код программы
```python
print("========№2========")
import matplotlib.pyplot as plt
import numpy as np


rng = np.random.default_rng(4)
n = 50
x = rng.uniform(-3, 3, n)
y_true = x**3 - 2 * x**2 + x + 5
y = y_true + rng.normal(0, 2.0, n)


x_grid = np.linspace(-3, 3, 200)

degrees = [1, 2, 3, 4, 5]
colors = ["red", "orange", "green", "purple", "brown"]
models = {}

print("--- Таблица результатов ---")
for deg in degrees:
  coef = np.polyfit(x, y, deg=deg)
  poly = np.poly1d(coef)
  models[deg] = (coef, poly)

  y_pred = poly(x)
  ss_res = np.sum((y - y_pred) ** 2)
  ss_tot = np.sum((y - np.mean(y)) ** 2)
  r2 = 1 - ss_res / ss_tot
  rmse = np.sqrt(ss_res / n)

  print(f"Степень {deg}: R2 = {r2:.4f}, RMSE = {rmse:.4f}")

print("
Коэффициенты степени 3:", np.round(models[3][0], 4))
print("Коэффициенты степени 5:", np.round(models[5][0], 4))
print(
    f"Прогноз при x=4: истина = {4**3 - 2*4**2 + 4 + 5:.2f}, степень 3 ="
    f" {models[3][1](4):.2f}, степень 5 = {models[5][1](4):.2f}"
)


fig, axes = plt.subplots(1, 4, figsize=(18, 4.5))

axes[0].scatter(x, y, color="steelblue", alpha=0.7, label="Данные")
axes[0].plot(
    x_grid,
    x_grid**3 - 2 * x_grid**2 + x_grid + 5,
    "k--",
    lw=2,
    label="Истина (deg=3)",
)
for deg, col in zip(degrees, colors):
  axes[0].plot(
      x_grid, models[deg][1](x_grid), color=col, lw=1.5, label=f"Степень {deg}"
  )
axes[0].set_title("Полиномы степеней 1–5")
axes[0].set_xlabel("x")
axes[0].set_ylabel("y")
axes[0].legend(fontsize=8)
axes[0].grid(True, alpha=0.3)


for idx, deg in enumerate([1, 3, 5], start=1):
  y_pred = models[deg][1](x)
  residuals = y - y_pred
  axes[idx].scatter(y_pred, residuals, color=colors[deg - 1], alpha=0.75)
  axes[idx].axhline(0, color="black", linestyle="--", lw=1)
  axes[idx].set_title(f"Остатки (степень {deg})")
  axes[idx].set_xlabel(r"Прогноз $\hat{y}$")
  axes[idx].set_ylabel(r"Остаток $y - \hat{y}$")
  axes[idx].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("2.png", dpi=150)
plt.show()
```

## Результаты

| Степень | $R^2$ | $	ext{RMSE}$ | Совпадает с истиной? |
| :---: | :---: | :---: | :---: |
| 1 | $0.7621$ | $4.3825$ | — |
| 2 | $0.8294$ | $3.7114$ | — |
| 3 | $0.9479$ | $2.0507$ | $x^3 - 2x^2 + x + 5$ (коэф. $1.08, -1.95, 0.64, 4.71$) |
| 4 | $0.9481$ | $2.0470$ | — |
| 5 | $0.9481$ | $2.0466$ | — |

![](2.png)

```text
--- Таблица результатов ---
Степень 1: R2 = 0.7621, RMSE = 4.3825
Степень 2: R2 = 0.8294, RMSE = 3.7114
Степень 3: R2 = 0.9479, RMSE = 2.0507
Степень 4: R2 = 0.9481, RMSE = 2.0470
Степень 5: R2 = 0.9481, RMSE = 2.0466

Коэффициенты степени 3: [ 1.076  -1.9487  0.6414  4.7061]
Коэффициенты степени 5: [-0.0065  0.0359  1.0982 -2.1527  0.6406  4.82  ]
Прогноз при x=4: истина = 41.00, степень 3 = 44.96, степень 5 = 45.71
```

**Анализ остатков и переобучения (пункты 5–6):**
* **Графики остатков:** На графике для **степени 1** сразу видно, что прямая не справляется с кубической зависимостью — остатки выстраиваются в явную волну/дугу. А вот для **степеней 3 и 5** точки просто хаотично разбросаны вокруг нуля без какой-либо закономерности.
* **Почему рост степени не всегда помогает:** Если задрать степень до 5, у полинома появляется слишком много гибкости, и он начинает подгоняться не под реальный закон, а под случайный шум конкретных точек. Из-за этого ошибка на обучающей выборке ($	ext{RMSE}$) почти не меняется ($2.0507 	o 2.0466$), но появляются лишние старшие коэффициенты, а сама кривая начинает подстраиваться под случайные выбросы — это и есть **переобучение**.

**Вывод:** Адекватной здесь будет модель **3-й степени** — она попадает в реальную кубическую зависимость, даёт высокий $R^2 = 0.9479$, ошибку $	ext{RMSE} = 2.0507$ (практически равную уровню шума $\sigma = 2.0$) и полностью убирает закономерности в остатках. Понять, что модель 5-й степени переобучилась, легко: $R^2$ и $	ext{RMSE}$ почти не улучшаются по сравнению с 3-й степенью, а график остатков остаётся таким же. При попытке предсказать значение за пределами отрезка (экстраполяция при $x = 4$, где истина равна $41.00$) полином 5-й степени даёт большую ошибку ($45.71$ против $44.96$ у 3-й степени), так как старшие слагаемые $x^5$ и $x^4$ начинают уводить кривую в сторону.

---
## Задание №3
## Код программы
```python
print("=====№3=====")


rng = np.random.default_rng(5)
n = 100
x1 = rng.uniform(0, 5, n)
x2 = rng.uniform(0, 5, n)
y_true = 2.0 * x1 + 3.0 * x2 + 4.0
y = y_true + rng.normal(0, 1.0, n)

X = np.column_stack([np.ones(n), x1, x2])
beta_mnk = np.linalg.solve(X.T @ X, X.T @ y)


beta_np = np.linalg.lstsq(X, y, rcond=None)[0]


beta_true = np.array([4.0, 2.0, 3.0])
errors = np.abs(beta_mnk - beta_true)

print("--- Коэффициенты (Задача 3) ---")
for i in range(3):
  print(
      f"beta_{i}: МНК = {beta_mnk[i]:.4f}, NumPy = {beta_np[i]:.4f}, Истина ="
      f" {beta_true[i]:.1f}, Ошибка = {errors[i]:.4f}"
  )

y_pred = X @ beta_mnk
residuals = y - y_pred

ss_res = np.sum(residuals**2)
ss_tot = np.sum((y - np.mean(y)) ** 2)
r2 = 1 - ss_res / ss_tot
rmse = np.sqrt(ss_res / n)

print(f"
R^2  = {r2:.4f}")
print(f"RMSE = {rmse:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

axes[0].scatter(y_pred, y, color="steelblue", alpha=0.7, label="Наблюдения")
min_val, max_val = min(y_pred.min(), y.min()), max(y_pred.max(), y.max())
axes[0].plot(
    [min_val, max_val],
    [min_val, max_val],
    "r--",
    lw=2,
    label=r"Идеал ($y = \hat{y}$)",
)
axes[0].set_xlabel(r"Прогноз $\hat{y}$")
axes[0].set_ylabel(r"Наблюдение $y$")
axes[0].set_title(r"Наблюдения $y$ против прогноза $\hat{y}$")
axes[0].legend()
axes[0].grid(True, alpha=0.3)

axes[1].scatter(y_pred, residuals, color="crimson", alpha=0.7)
axes[1].axhline(0, color="black", linestyle="--", lw=1)
axes[1].set_xlabel(r"Прогноз $\hat{y}$")
axes[1].set_ylabel(r"Остаток $y - \hat{y}$")
axes[1].set_title("График остатков")
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("3.png", dpi=150)
plt.show()
```

### Результаты
| Коэффициент | МНК | NumPy | Истина | Ошибка |
| :--- | :---: | :---: | :---: | :---: |
| $eta_0$ | $4.0334$ | $4.0334$ | $4.0$ | $0.0334$ |
| $eta_1$ | $1.9172$ | $1.9172$ | $2.0$ | $0.0828$ |
| $eta_2$ | $3.0833$ | $3.0833$ | $3.0$ | $0.0833$ |

* $R^2 = 0.9712$
* $	ext{RMSE} = 0.9454$

![](3.png)

```text
beta_0: МНК = 4.0334, NumPy = 4.0334, Истина = 4.0, Ошибка = 0.0334
beta_1: МНК = 1.9172, NumPy = 1.9172, Истина = 2.0, Ошибка = 0.0828
beta_2: МНК = 3.0833, NumPy = 3.0833, Истина = 3.0, Ошибка = 0.0833

R^2  = 0.9712
RMSE = 0.9454
```

**Анализ графиков:**
* На первом графике точки плотно лежат вдоль красной пунктирной прямой $y = \hat{y}$ с небольшим разбросом примерно в $\pm 1$–$2$ единицы. Это как раз соответствует заданному шуму $\sigma = 1.0$, и наше значение $	ext{RMSE} = 0.9454$ с ним почти совпадает.
* На графике остатков точки раскиданы хаотично и симметрично вокруг нуля без всяких закономерностей. Это подтверждает, что линейная модель здесь полностью адекватна ($R^2 = 0.9712$).

**Вывод:** Переход в МНК от одной переменной к двум (и вообще к любому их количеству) сводится просто к добавлению новых столбцов с признаками в матрицу $X$ и расширению вектора параметров $eta$. Сама матричная формула $eta = (X^T X)^{-1} X^T y$ вообще не меняется: в векторном виде минимизация суммы квадратов ошибок $\|y - Xeta\|^2 	o \min$ геометрически всегда означает одно и то же (ортогональную проекцию вектора $y$ на пространство столбцов $X$), сколько бы признаков ни было. Первый столбец из единиц в матрице $X$ нужен для свободного члена $eta_0$ (смещения). Без него модель насильно тянула бы плоскость строго через ноль ($eta_0 = 0$), из-за чего коэффициенты $eta_1$ и $eta_2$ сильно перекосило бы, а в остатках появился бы явный сдвиг.
