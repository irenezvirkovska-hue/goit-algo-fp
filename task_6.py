items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items, budget):
    """
    Жадібний алгоритм.
    Вибирає страви за найкращим співвідношенням:
    calories / cost.
    """

    # Сортуємо страви за співвідношенням калорій до вартості
    sorted_items = sorted(
        items.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True
    )

    selected_items = []
    total_cost = 0
    total_calories = 0

    for name, data in sorted_items:
        cost = data["cost"]
        calories = data["calories"]

        # Беремо страву тільки якщо вона поміщається в бюджет
        if total_cost + cost <= budget:
            selected_items.append(name)
            total_cost += cost
            total_calories += calories

    return selected_items, total_cost, total_calories


def dynamic_programming(items, budget):
    """
    Алгоритм динамічного програмування.
    Обчислює оптимальний набір страв для максимальної калорійності.
    """

    item_names = list(items.keys())
    n = len(item_names)

    # dp[i][w] - максимальна кількість калорій,
    # яку можна отримати з перших i страв при бюджеті w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    # Заповнюємо таблицю dp
    for i in range(1, n + 1):
        name = item_names[i - 1]
        cost = items[name]["cost"]
        calories = items[name]["calories"]

        for w in range(1, budget + 1):
            # Якщо поточна страва дорожча за доступний бюджет,
            # її не беремо
            if cost > w:
                dp[i][w] = dp[i - 1][w]
            else:
                # Або не беремо страву,
                # або беремо її і додаємо калорії
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - cost] + calories
                )

    # Відновлюємо список вибраних страв
    selected_items = []
    w = budget

    for i in range(n, 0, -1):
        # Якщо значення змінилося, значить страва була взята
        if dp[i][w] != dp[i - 1][w]:
            name = item_names[i - 1]
            selected_items.append(name)
            w -= items[name]["cost"]

    selected_items.reverse()

    total_cost = sum(items[item]["cost"] for item in selected_items)
    total_calories = sum(items[item]["calories"] for item in selected_items)

    return selected_items, total_cost, total_calories


# -------------------------------
# ТЕСТУВАННЯ
# -------------------------------

budget = 100

greedy_result = greedy_algorithm(items, budget)
dp_result = dynamic_programming(items, budget)

print(f"Бюджет: {budget}")

print("\nЖадібний алгоритм:")
print(f"Обрані страви: {greedy_result[0]}")
print(f"Загальна вартість: {greedy_result[1]}")
print(f"Загальна калорійність: {greedy_result[2]}")

print("\nДинамічне програмування:")
print(f"Обрані страви: {dp_result[0]}")
print(f"Загальна вартість: {dp_result[1]}")
print(f"Загальна калорійність: {dp_result[2]}")