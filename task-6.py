from typing import Dict, List, Tuple


Item = Dict[str, Dict[str, int]]


def greedy_algorithm(items: Item, budget: int) -> Tuple[List[str], int, int]:
    if budget <= 0:
        return [], 0, 0

    sorted_items = sorted(
        items.items(),
        key=lambda kv: kv[1]["calories"] / kv[1]["cost"],
        reverse=True,
    )

    chosen = []
    total_cost = 0
    total_calories = 0

    for name, info in sorted_items:
        cost = info["cost"]
        calories = info["calories"]
        if total_cost + cost <= budget:
            chosen.append(name)
            total_cost += cost
            total_calories += calories

    return chosen, total_cost, total_calories


def dynamic_programming(items: Item, budget: int) -> Tuple[List[str], int, int]:
    if budget <= 0:
        return [], 0, 0

    names = list(items.keys())
    costs = [items[name]["cost"] for name in names]
    calories = [items[name]["calories"] for name in names]
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        c = costs[i - 1]
        cal = calories[i - 1]
        for b in range(budget + 1):
            if c <= b:
                dp[i][b] = max(dp[i - 1][b], dp[i - 1][b - c] + cal)
            else:
                dp[i][b] = dp[i - 1][b]

    chosen = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            chosen.append(names[i - 1])
            b -= costs[i - 1]

    chosen.reverse()
    total_cost = sum(items[name]["cost"] for name in chosen)
    total_calories = sum(items[name]["calories"] for name in chosen)
    return chosen, total_cost, total_calories


if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350},
    }
    budget = 100

    greedy_choice, greedy_cost, greedy_calories = greedy_algorithm(items, budget)
    print("Greedy algorithm:")
    print(f"  Items: {greedy_choice}")
    print(f"  Total cost: {greedy_cost}")
    print(f"  Total calories: {greedy_calories}")

    dp_choice, dp_cost, dp_calories = dynamic_programming(items, budget)
    print("\nDynamic programming:")
    print(f"  Items: {dp_choice}")
    print(f"  Total cost: {dp_cost}")
    print(f"  Total calories: {dp_calories}")
