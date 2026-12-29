def main():
    Data = []

    Size = int(input("Enter no of elements : "))
    print("Enter elements : ")

    for i in range(Size):
        Data.append(int(input()))

    Ret = list(filter(lambda X: X%3==0 and X%5==0,Data))

    print("Original List :", Data)
    print ("Numbers divisible by 3 and 5 are :", Ret)

if __name__=="__main__":
    main()