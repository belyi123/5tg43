import numpy as np

C = np.random.randint(1, 10, (3, 3, 3))
print("Оригінальний масив C:\n", C)

# Сума по першій осі
sum_axis0 = np.sum(C, axis=0)
print("Сума по осі 0:\n", sum_axis0)

# Сума по другій осі
sum_axis1 = np.sum(C, axis=1)
print("Сума по осі 1:\n", sum_axis1)

# Загальна сума
total_sum = np.sum(C)
print("Загальна сума елементів масиву:", total_sum)
