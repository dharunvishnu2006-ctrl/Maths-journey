# 1. Create a DP array.
# 2. Initialise all values to infinity.
# 3. Set dp[0] = 0.
# 4. Try every coin for each amount.
# 5. Update the minimum coin count.
# 6. Return -1 if the target is unreachable.

def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1


print(coin_change([1], 0))
print(coin_change([2], 3))
print(coin_change([1], 5))
print(coin_change([1, 2, 5], 11))