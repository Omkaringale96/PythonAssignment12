def Countdigits(No):
    Count = 0
    if No==0:
        return 0

    else:
        while(No>1):
            No = No//10

            Count +=1
        return Count


    

def main():
    Num=int(input("Enter Number"))

    Result= Countdigits(Num)

    print(Result)

if __name__=="__main__":
    main()