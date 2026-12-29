Find_Max = lambda A,B,C: A if( A>B and A>C) else B if(B>A and B>C) else C

def main():

    A = int(input ("Enter number :"))
    B = int(input ("Enter number :"))
    C = int(input ("Enter number :"))

    Result = Find_Max(A,B,C)

    print ("Maximum number is :", Result)

if __name__ == "__main__":
    main()