from functools import reduce

def main():

    Data = []
    Size = int(input("Enter number of elements :"))
    print("No of elements")

    for i in range(Size):
        Data.append(int(input()))
         
    print("List  of numbers :", Data)

    Ret = reduce(lambda X,Y :X if X<Y else Y,Data)
    print("Minimum Number from list is :", Ret)

if __name__=="__main__":
    main()