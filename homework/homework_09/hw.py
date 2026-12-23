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
plt.show()


#2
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

print("\nКоэффициенты степени 3:", np.round(models[3][0], 4))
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


#3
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

print(f"\nR^2  = {r2:.4f}")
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

# Правый график: остатки от прогноза y_hat
axes[1].scatter(y_pred, residuals, color="crimson", alpha=0.7)
axes[1].axhline(0, color="black", linestyle="--", lw=1)
axes[1].set_xlabel(r"Прогноз $\hat{y}$")
axes[1].set_ylabel(r"Остаток $y - \hat{y}$")
axes[1].set_title("График остатков")
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("3.png", dpi=150)
plt.show()
