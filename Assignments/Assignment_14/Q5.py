CheckEven = lambda X: True if X %2 ==0 else False

def main():

    X = int(input("Enter value :"))
    result = CheckEven(X)
    print(result)

if __name__=="__main__":
    main()