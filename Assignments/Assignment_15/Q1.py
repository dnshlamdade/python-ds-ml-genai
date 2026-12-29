def main():
    Size = int(input("Enter number of elements :"))
    
    Data = []

    print("Enter elements")

    for i in range(Size):
        Data.append(int(input()))

    Squares = list(map(lambda X : X**2,Data))

    print("Original Data :",Data)
    print("Squares of Data :", Squares)

if __name__=="__main__":
    main()