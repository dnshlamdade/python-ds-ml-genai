Find_Max = lambda A,B : A if A>B else B

def main():
    No1 = int(input("Enter value :"))
    No2 = int(input("Enter value :"))

    result = Find_Max(No1,No2)
    print("Maximum Number is : ",result)

if __name__=="__main__":
    main()