n = int(input())
enemy_power = list(map(int, input().split()))
result = []

for i in range(n):
    for j in range(i, n):
        if enemy_power[i] < enemy_power[j]:
            result.append(j - i)
            break
        while enemy_power[i] >= enemy_power[j] and j == n - 1:
            result.append(0)
            break

print(*result)

# 8
# 73 74 75 71 69 72 76 73