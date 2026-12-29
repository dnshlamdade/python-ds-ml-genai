def main():
    Data = []
    Size = int(input("Enter number of strings: "))
    print("Enter Elements")

    for i in range(Size):
        Data.append(str(input()))

    Ret = list(filter(lambda X:len(X)>5,Data))
    print("List having length greater than 5: ",Ret)

if __name__=="__main__":
    main()