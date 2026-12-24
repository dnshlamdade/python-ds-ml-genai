def Even_Number(n):
    Data = list()

    for i in range(2,n+1,2):
        Data.append(i)
    return Data

No = int(input("Input :"))
print("Output :",Even_Number(No))

