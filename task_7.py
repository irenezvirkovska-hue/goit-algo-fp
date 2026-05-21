import random
import matplotlib.pyplot as plt


# Аналітичні ймовірності
analytical_probabilities = {
    2: 2.78,
    3: 5.56,
    4: 8.33,
    5: 11.11,
    6: 13.89,
    7: 16.67,
    8: 13.89,
    9: 11.11,
    10: 8.33,
    11: 5.56,
    12: 2.78
}


def monte_carlo_dice_simulation(num_rolls):
    sums_count = {i: 0 for i in range(2, 13)}

    for _ in range(num_rolls):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        total = dice1 + dice2
        sums_count[total] += 1

    probabilities = {}

    for total, count in sums_count.items():
        probabilities[total] = (count / num_rolls) * 100

    return probabilities


# Кількість симуляцій
num_rolls = 100000

# Запуск симуляції
monte_carlo_results = monte_carlo_dice_simulation(num_rolls)

# Вивід таблиці
print("Сума | Монте-Карло (%) | Аналітична (%)")
print("-" * 40)

for total in range(2, 13):
    print(
        f"{total:>4} | "
        f"{monte_carlo_results[total]:>14.2f} | "
        f"{analytical_probabilities[total]:>13.2f}"
    )

# Побудова графіка
sums = list(range(2, 13))
monte_carlo_values = [monte_carlo_results[s] for s in sums]
analytical_values = [analytical_probabilities[s] for s in sums]

plt.figure(figsize=(10, 6))

plt.bar(sums, monte_carlo_values, alpha=0.7, label="Монте-Карло")
plt.plot(sums, analytical_values, marker="o", label="Аналітичні")

plt.xlabel("Сума на кубиках")
plt.ylabel("Ймовірність (%)")
plt.title("Порівняння Монте-Карло та аналітичних ймовірностей")
plt.legend()
plt.grid(True)

plt.show()