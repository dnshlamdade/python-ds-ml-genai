def fact(n):
    result = 1
    for i in range(1,n+1):
        result = result *i
    return result

X = int(input("Enter value :"))
print("Input:", X)
print("Output :", fact(X))