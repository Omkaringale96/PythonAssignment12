def Sumdigits(No):
    Sum = 0
    
    while(No>1):
            Digit = No%10
            Sum = Sum + Digit
            No = No//10
    return Sum


    

def main():
    Num=int(input("Enter Number"))

    Result= Sumdigits(Num)

    print(Result)

if __name__=="__main__":
    main()