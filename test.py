def add(a,b):
    return a+b
result = []
for num in range(1000, 3001):
    temp = num
    flag = True
    while temp > 0:
        digit = temp % 10 
        if digit % 2 != 0:
            flag = False
            break
        temp //= 10
    if flag:
        result.append(str(num))  # Convert to string so .join() works

print(",".join(result))