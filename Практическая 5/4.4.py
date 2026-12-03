A = [[-56.0, 27.0, 14.0],[45.0, -85.0, 21.0],[23.0, -45.0, -81.0]]
B = [-11.0, 32.0, 75.0]
eps = 0.001

# Проверка условия диагонального преобладания
is_convergent = True
for i in range(len(A)):
    diag = abs(A[i][i])
    other_sum = sum(abs(A[i][j]) for j in range(len(A)) if j != i)
    if diag <= other_sum:
        is_convergent = False
        break

if not is_convergent:
    print("Условие диагонального преобладания не выполнено!")
else:
    print("Условие сходимости выполнено.\n")

    x = [0.0, 0.0, 0.0]
    iteration = 0

    print(f"{'Итер.':<6} | {'x1':>10} | {'x2':>10} | {'x3':>10} | {'max_d':>10}")
    print("-" * 58)

    while True:
        iteration += 1
        x_new = [0.0, 0.0, 0.0]

        # Итерационные формулы метода простой итерации
        x_new[0] = (B[0] - A[0][1] * x[1] - A[0][2] * x[2]) / A[0][0]
        x_new[1] = (B[1] - A[1][0] * x[0] - A[1][2] * x[2]) / A[1][1]
        x_new[2] = (B[2] - A[2][0] * x[0] - A[2][1] * x[1]) / A[2][2]

        # Максимальная погрешность на текущей итерации
        max_diff = max(abs(x_new[i] - x[i]) for i in range(3))

        print(f"{iteration:<6} | {x_new[0]:>10.5f} | {x_new[1]:>10.5f} | {x_new[2]:>10.5f} | {max_diff:>10.5f}")

        x = x_new
        if max_diff < eps:
            break

    print(f"\nОтвет (достигнут на {iteration}-й итерации):")
    print(f"x1 = {x[0]:.3f}, x2 = {x[1]:.3f}, x3 = {x[2]:.3f}")
