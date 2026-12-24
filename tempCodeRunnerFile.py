result = []
for num in range (1000,3001):
    temp = num
    flag = True
    while temp > 0:
        digit = temp % 10 
        if digit % 2 == 0:
            flag = False
            break
        temp //= 10
    if flag == True:
        result.append(num)
print(result)  