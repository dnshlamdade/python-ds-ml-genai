def main():
    Data = []

    Size = int(input("Enter number of elements :"))

    for i in range(Size):
        Data.append(int(input()))

    Count_Even = len(list(filter(lambda X:X%2==0,Data)))

    print("Original List :", Data)
    print("Count of Even Numbers :",Count_Even)

if __name__ == "__main__":
    main()