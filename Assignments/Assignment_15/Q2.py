def main():
    Size = int(input("Enter number of elements :"))
    
    Data = []

    print("Enter elements")

    for i in range(Size):
        Data.append(int(input()))

    CheckEven = list(filter(lambda X : X%2==0,Data))

    print("Original list :",Data)
    print("Filtered Even number list :", CheckEven)

if __name__=="__main__":
    main()