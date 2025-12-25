def find_coins_greedy(amount, coins=[50, 25, 10, 5, 2, 1]):
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            amount %= coin
            result[coin] = count
    return result

def find_min_coins(amount, coins=[50, 25, 10, 5, 2, 1]):
    # Ініціалізуємо масив для зберігання мінімальної кількості монет для кожної суми
    # Встановлюємо значення нескінченність (float('inf'))
    min_coins_required = [0] + [float('inf')] * amount
    # Масив для відстеження останньої доданої монети для відновлення результату
    last_coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and min_coins_required[i - coin] + 1 < min_coins_required[i]:
                min_coins_required[i] = min_coins_required[i - coin] + 1
                last_coin_used[i] = coin

    # Відновлюємо кількість монет кожного номіналу
    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = last_coin_used[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin
        
    return result

# Перевірка
sum_to_change = 113
print(f"Жадібний: {find_coins_greedy(sum_to_change)}")
print(f"Динамічний: {find_min_coins(sum_to_change)}")