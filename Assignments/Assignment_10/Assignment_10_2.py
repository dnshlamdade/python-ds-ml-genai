def sum_natural_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total

num = int(input("Enter a number: "))
print("Input:", num)
print("Output:", sum_natural_numbers(num))