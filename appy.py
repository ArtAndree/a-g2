# Дан двумерный массив (список списков)
matrix = [
    [3, 2, 1],
    [1, 5, 2],
    [2, 4, 3],
]

print("Исходный массив:")
for i in range(len(matrix)):
    print(matrix[i])

n = len(matrix)  # количество строк

for i in range(n - 1):
    for j in range(n - 1 - i):
        if matrix[j][0] > matrix[j + 1][0]:
            temp = matrix[j]
            matrix[j] = matrix[j + 1]
            matrix[j + 1] = temp
print("\nОтсортированный массив (по первому элементу каждой строки):")
for i in range(len(matrix)):
    print(matrix[i])