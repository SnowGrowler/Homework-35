#!/usr/bin/env python3
COINS = [500, 100, 10, 5, 1]

def print_coin_combinations(n: int) -> int:
    counts = [0]*len(COINS)
    total = 0
    def dfs(i, rem):
        nonlocal total
        if i == len(COINS)-1:
            if rem % COINS[i] == 0:
                counts[i] = rem // COINS[i]
                parts = [f"{counts[j]}x{COINS[j]}" for j in range(len(COINS)) if counts[j]]
                print(", ".join(parts) or "0")
                total += 1
            return
        for k in range(rem//COINS[i] + 1):
            counts[i] = k
            dfs(i+1, rem - k*COINS[i])
        counts[i] = 0
    dfs(0, n)
    return total

if __name__ == "__main__":
    try:
        n = int(input("n: ").strip())
        print(f"Total: {print_coin_combinations(max(0, n))}")
    except Exception:
        print("Enter a non-negative integer.")