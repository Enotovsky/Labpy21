import numpy as np

A = np.random.randint(1, 11, size=(5, 5))
B = np.random.randint(1, 11, size=(5, 5))

print("Матрица A:\n", A)
print("Матрица B:\n", B)

matrix_product = A @ B
print("Матричное произведение:\n", matrix_product)

det_A = np.linalg.det(A)
print(f"Определитель A: {det_A:.2f}")

B_transposed = B.T
print("Транспонированная B:\n", B_transposed)

try:
    A_inv = np.linalg.inv(A)
    print("Обратная матрица A:\n", A_inv)
except np.linalg.LinAlgError:
    print("Матрица A вырождена, обратной не существует")

C = A.sum(axis=1).reshape(-1, 1)
x = np.linalg.solve(A, C)
print("Решение системы A*x = C:\n", x)