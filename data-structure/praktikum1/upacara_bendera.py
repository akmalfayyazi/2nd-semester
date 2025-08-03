n = int(input())
tinggi = list(map(int, input().split()))
result = []

for i in range(n):
    for j in range(i, -1, -1):
        if tinggi[i] < tinggi[j]:
            result.append(j)
            break
        while tinggi[i] >= tinggi[j] and j == 0:
            result.append(-1)
            break
        
print(*result)

# 10
# 5 3 3 4 9 2 7 5 2 4