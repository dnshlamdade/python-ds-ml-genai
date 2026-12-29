CheckDiv = lambda X: True if X %5 ==0 else False

def main():

    X = int(input("Enter value :"))
    result = CheckDiv(X)
    print(result)

if __name__=="__main__":
    main()