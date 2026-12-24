def Odd_Number(n):
    Data = list()

    for i in range(1,n+1,2):
        Data.append(i)
    return Data

No = int(input("Input :"))
print("Output :",Odd_Number(No))