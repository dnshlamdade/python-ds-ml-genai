def main():

    Data = []
    Size = int(input("Enter number of elements :"))
    print("No of elements")

    for i in range(Size):
        Data.append(int(input()))
         
    print("List  of numbers :", Data)

    Checkodd = list(filter(lambda X : X%2 !=0,Data))
    print("Filtered Odd numbers :", Checkodd)

if __name__=="__main__":
    main()