n = list(input())
result = []
num = []
ops = []
for i in n:
    if i.isdigit():
        if i == '0':
            num[-1] = num[-1] + '0'
            continue
        num.append(i)
    elif i == '(':
        ops.append(i)
    elif i != ')':
        ops.append(i)
    elif i == ')':
        while ops[-1] != '(':
            num.append(ops.pop())
        ops.pop()

for _ in range(len(ops)):
    num.append(ops.pop())

for i in num:
    if i.isdigit():
        result.append(i)
    elif i == '*':
        res = int(result.pop()) * int(result.pop())
        result.append(res)
    elif i == '/':
        res1 = int(result.pop())
        res2 = int(result.pop())
        result.append(int(res2 / res1))
    elif i == '+':
        res = int(result.pop()) + int(result.pop())
        result.append(res)
    elif i == '-':
        res1 = int(result.pop())
        res2 = int(result.pop())
        result.append(res2 - res1)

print(*result)